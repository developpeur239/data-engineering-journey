"""Audit « parcours client » des sites de piscinistes.

On se met à la place d'un particulier qui veut un devis de piscine et on note les fuites visibles,
sans jamais soumettre de formulaire (aucune fausse demande n'est envoyée aux entreprises).
"""
import html, re, time, urllib.parse, urllib.request

UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120 Safari/537.36"
PHONE = re.compile(r"(?:\+33\s?\(?0?\)?\s?|\b0)[1-9](?:[\s.\-]?\d{2}){4}\b")


def fetch(url, timeout=15):
    t0 = time.time()
    try:
        req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept-Language": "fr-FR,fr;q=0.9"})
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.geturl(), r.read(1_500_000).decode("utf-8", "ignore"), round(time.time() - t0, 1)
    except Exception:
        return None, "", None


def text(h):
    h = re.sub(r"(?is)<(script|style|noscript|svg)[^>]*>.*?</\1>", " ", h)
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", h)))


def norm(s):
    import unicodedata
    return unicodedata.normalize("NFKD", s or "").encode("ascii", "ignore").decode().lower()


CHECKS = {
    # (libellé de la fuite si ABSENT, test sur la page d'accueil / le site)
    "tel_haut_de_page": "Numéro de téléphone pas visible en haut de la page d'accueil",
    "tel_cliquable": "Pas de numéro cliquable sur mobile (lien tel:)",
    "formulaire_devis": "Pas de formulaire de demande de devis accessible",
    "devis_accueil": "Pas d'appel « devis » visible dès la page d'accueil",
    "prise_rdv": "Pas de prise de rendez-vous en ligne (visite, étude, showroom)",
    "prix": "Aucun prix ni fourchette de prix affiché",
    "delai_reponse": "Aucun délai de réponse promis (ex. « réponse sous 24 h »)",
    "avis_clients": "Avis clients / note Google non affichés",
    "realisations": "Pas de page réalisations / galerie de projets",
    "capture_email": "Aucun moyen de récupérer les visiteurs pas encore prêts (guide, catalogue, newsletter)",
    "chat": "Pas de chat ni de contact WhatsApp/SMS",
}


BOTWALL = re.compile(r"verification required|captcha|checking your browser|access denied|attention required|just a moment", re.I)


def audit(url):
    final, h, t = fetch(url)
    if h and BOTWALL.search(text(h)[:600]):
        alt = url.replace("://www.", "://") if "://www." in url else url.replace("://", "://www.")
        final, h, t = fetch(alt)
        if h and BOTWALL.search(text(h)[:600]):
            return {"site_ok": False, "url": url, "audit_impossible": "page anti-robot"}
    if not h:
        return {"site_ok": False}
    host = urllib.parse.urlparse(final).netloc
    low = norm(text(h))
    head = norm(text(h)[:1500])                               # ≈ en-tête et premier écran (texte visible)
    raw = h.lower()
    # pages internes utiles : contact, devis, réalisations, tarifs
    links = []
    for l in re.findall(r'href="([^"#]+)"', h):
        a = urllib.parse.urljoin(final, l)
        if urllib.parse.urlparse(a).netloc == host and re.search(
                r"contact|devis|realisation|galerie|tarif|prix|rendez|rdv|avis|projet", a, re.I) and a not in links:
            links.append(a)
    pages = {final: h}
    for a in links[:6]:
        _, hh, _ = fetch(a)
        if hh:
            pages[a] = hh
    allraw = " ".join(p.lower() for p in pages.values())
    alltxt = norm(" ".join(text(p) for p in pages.values()))
    r = {"site_ok": True, "url": final, "temps_chargement_s": t, "https": final.startswith("https"),
         "mobile_viewport": 'name="viewport"' in raw}
    r["tel_haut_de_page"] = bool(PHONE.search(head))
    r["tel_cliquable"] = 'href="tel:' in raw
    r["formulaire_devis"] = ("<form" in allraw and re.search(r"devis|projet|contact", alltxt) is not None) or \
                            bool(re.search(r"typeform|jotform|hubspot|wpforms|contact-form-7|gravityforms|elementor-form", allraw))
    r["devis_accueil"] = bool(re.search(r"devis (?:gratuit|personnalise|offert)|demande(?:z|r)? (?:un|votre) devis|estimation gratuite", low))
    r["prise_rdv"] = bool(re.search(r"calendly|agenda\.|zcal|youcanbook|setmore|planity|prendre rendez|prenez rendez|reserver (?:une|votre) (?:visite|etude|rendez)", alltxt + allraw))
    r["prix"] = bool(re.search(r"a partir de \d|\d[\d\s.]*\s?(?:€|euros?)\s?(?:ttc|ht)?", alltxt))
    r["delai_reponse"] = bool(re.search(r"(?:sous|en|dans les) (?:24|48|72) ?h|reponse (?:rapide|sous|en)|rappel(?:e|ons)? (?:sous|en|dans)", alltxt))
    r["avis_clients"] = bool(re.search(r"avis (?:clients?|google)|temoignages?|\d[,.]\d ?/ ?5|trustpilot|guest ?suite|avis verifies|etoiles", alltxt + allraw))
    r["realisations"] = bool(re.search(r"realisations?|galerie|nos projets|portfolio", alltxt))
    r["capture_email"] = bool(re.search(r"newsletter|telecharge(?:z|r) (?:notre|le|votre) (?:guide|catalogue|brochure)|recevoir (?:notre|le) (?:guide|catalogue)|guide gratuit|catalogue gratuit", alltxt))
    r["chat"] = bool(re.search(r"tawk|crisp|intercom|livechat|tidio|zendesk|wa\.me|whatsapp|messenger", allraw))
    # Signaux de publicité payante et d'outillage marketing
    r["google_ads"] = bool(re.search(r"aw-\d{6,}|googleadservices|gtag\('config', ?'aw-", allraw))
    r["meta_pixel"] = bool(re.search(r"fbq\(|connect\.facebook\.net/[a-z_]+/fbevents", allraw))
    r["google_analytics"] = bool(re.search(r"g-[a-z0-9]{6,}|googletagmanager|google-analytics", allraw))
    r["franchise"] = bool(re.search(r"desjoyaux|diffazur|caron piscines|esprit piscine|aquilus|mondial piscine|magiline|everblue|"
                                    r"cash piscines|hydrosud|waterair|piscines ibiza|carre bleu|aboral|piscinelle|marinal|"
                                    r"generation piscine|piscines bleu|eurospa|l'eau de mer", low))
    r["tel_trouves"] = list(dict.fromkeys(re.sub(r"\D", "", x) for x in PHONE.findall(text(h))))[:2]
    r["titre"] = html.unescape(re.search(r"<title[^>]*>(.*?)</title>", h, re.S | re.I).group(1).strip())[:120] \
        if re.search(r"<title[^>]*>(.*?)</title>", h, re.S | re.I) else ""
    r["fuites"] = [lib for k, lib in CHECKS.items() if not r[k]]
    if t and t > 4:
        r["fuites"].append(f"Page d'accueil lente ({t} s)")
    if not r["mobile_viewport"]:
        r["fuites"].append("Site non adapté au mobile")
    if not r["https"]:
        r["fuites"].append("Site non sécurisé (pas de HTTPS)")
    r["nb_fuites"] = len(r["fuites"])
    return r
