// Audit visuel des sites de piscinistes avec un vrai navigateur (Chromium / Playwright).
// Aucune interaction avec les sites : pas de clic, pas de formulaire, pas d'acceptation de cookies.
// Usage : node audit_visuel.js sites.json captures/ resultats.json
const { chromium, devices } = require('playwright');
const fs = require('fs');

const [, , sitesFile, outDir, outFile] = process.argv;
const sites = JSON.parse(fs.readFileSync(sitesFile, 'utf8'));
fs.mkdirSync(outDir, { recursive: true });

const PHONE = /(?:\+33\s?\(?0?\)?\s?|\b0)[1-9](?:[\s.\-]?\d{2}){4}\b/;
const CTA = /devis|estimation|étude (?:gratuite|personnalisée)|projet|rendez-vous|rdv|contactez|nous contacter|appelez/i;

// Éléments visibles dans le premier écran (sans défilement)
async function aboveFold(page) {
  return await page.evaluate(({ phoneSrc, ctaSrc }) => {
    const PHONE = new RegExp(phoneSrc), CTA = new RegExp(ctaSrc, 'i');
    const H = window.innerHeight, W = window.innerWidth;
    const vis = el => {
      const r = el.getBoundingClientRect(), s = getComputedStyle(el);
      return r.width > 0 && r.height > 0 && r.top < H && r.bottom > 0 && r.left < W && r.right > 0 &&
             s.visibility !== 'hidden' && s.display !== 'none' && parseFloat(s.opacity || '1') > 0.05;
    };
    const els = [...document.querySelectorAll('a, button, span, p, div, li, h1, h2, h3, strong')].filter(vis);
    const ownText = el => [...el.childNodes].filter(n => n.nodeType === 3).map(n => n.textContent).join(' ').trim();
    const phoneEl = els.find(el => PHONE.test(ownText(el)) || (el.tagName === 'A' && /^tel:/.test(el.getAttribute('href') || '')));
    const ctaEl = [...document.querySelectorAll('a, button, input[type=submit]')].filter(vis)
      .find(el => CTA.test((el.innerText || el.value || '').trim()) && (el.innerText || el.value || '').length < 60);
    const telLink = [...document.querySelectorAll('a[href^="tel:"]')].some(vis);
    const cookie = [...document.querySelectorAll('div, section, aside')].filter(vis)
      .some(el => /cookie|consentement|traceurs/i.test(el.innerText || '') && (el.innerText || '').length < 1500 &&
                  el.getBoundingClientRect().height > 60 && ['fixed', 'sticky'].includes(getComputedStyle(el).position));
    return { tel_visible: !!phoneEl, tel_texte: phoneEl ? (phoneEl.innerText || phoneEl.getAttribute('href') || '').slice(0, 40) : '',
             cta_visible: !!ctaEl, cta_texte: ctaEl ? (ctaEl.innerText || ctaEl.value || '').trim().slice(0, 50) : '',
             tel_cliquable_visible: telLink, bandeau_cookies: cookie,
             hauteur_page: document.documentElement.scrollHeight, hauteur_ecran: H };
  }, { phoneSrc: PHONE.source, ctaSrc: CTA.source });
}

async function adsTransparency(page, domain) {
  const res = {};
  for (const [key, q] of [['annonces_google_total', ''], ['annonces_google_30j', '&preset-date=Last+30+days']]) {
    try {
      await page.goto(`https://adstransparency.google.com/?region=FR&domain=${domain}${q}`, { waitUntil: 'networkidle', timeout: 45000 });
      await page.waitForTimeout(4000);
      const t = (await page.innerText('body')).replace(/\s+/g, ' ');
      const m = t.match(/(~?\s?[\d\s.,]+(?:k|K)?)\s+annonces?\b/);
      res[key] = /Aucune annonce trouvée/.test(t) ? 0 : (m ? m[1].trim() : '?');
      const adv = [...t.matchAll(/([A-Za-zÀ-ÿ0-9&' .\-]{3,60}) Validé/g)].map(x => x[1].trim());
      if (adv.length) res.annonceurs = [...new Set(adv)].slice(0, 3).join(' / ');
    } catch (e) { res[key] = 'erreur'; }
  }
  return res;
}

(async () => {
  const browser = await chromium.launch();
  const desk = await browser.newContext({ viewport: { width: 1366, height: 768 }, locale: 'fr-FR' });
  const mob = await browser.newContext({ ...devices['iPhone 13'], locale: 'fr-FR' });
  const ats = await (await browser.newContext({ locale: 'fr-FR' })).newPage();
  const out = {};
  for (const [siren, url] of Object.entries(sites)) {
    const r = { url };
    try {
      // --- ordinateur
      const p = await desk.newPage(); const reqs = [];
      p.on('request', q => reqs.push(q.url()));
      const t0 = Date.now();
      await p.goto(url, { waitUntil: 'domcontentloaded', timeout: 30000 });
      await p.waitForTimeout(3500);
      r.chargement_s = +((Date.now() - t0) / 1000).toFixed(1);
      r.final_url = p.url();
      r.ordinateur = await aboveFold(p);
      r.texte = (await p.innerText('body')).replace(/\s+/g, ' ').slice(0, 60000);
      await p.screenshot({ path: `${outDir}/${siren}_ordi_ecran1.jpg`, type: 'jpeg', quality: 60 });
      await p.screenshot({ path: `${outDir}/${siren}_ordi_page.jpg`, type: 'jpeg', quality: 45, fullPage: true,
                           clip: undefined }).catch(() => {});
      r.pixels_avant_consentement = [...new Set(reqs.filter(u => /googleadservices|googleads\.g\.doubleclick|\/pagead\/conversion|facebook\.com\/tr\b|fbevents\.js|analytics\.tiktok/.test(u))
                                                    .map(u => u.split('?')[0]))].slice(0, 5);
      r.gtm = reqs.some(u => /googletagmanager\.com\/gtm\.js/.test(u));
      await p.close();
      // --- mobile
      const m = await mob.newPage();
      await m.goto(url, { waitUntil: 'domcontentloaded', timeout: 30000 });
      await m.waitForTimeout(3500);
      r.mobile = await aboveFold(m);
      await m.screenshot({ path: `${outDir}/${siren}_mobile_ecran1.jpg`, type: 'jpeg', quality: 60 });
      await m.close();
      r.ok = true;
    } catch (e) { r.ok = false; r.erreur = e.message.slice(0, 120); }
    // --- publicité Google (Centre de transparence)
    const domain = (r.final_url || url).replace(/^https?:\/\/(www\.)?/, '').split('/')[0];
    Object.assign(r, await adsTransparency(ats, domain));
    out[siren] = r;
    console.log(siren, domain, r.ok ? 'ok' : 'ERR', '| tel ordi', r.ordinateur?.tel_visible, '| cta ordi', r.ordinateur?.cta_visible,
                '| tel mob', r.mobile?.tel_visible, '| cta mob', r.mobile?.cta_visible, '| ads', r.annonces_google_total, '/30j', r.annonces_google_30j);
    fs.writeFileSync(outFile, JSON.stringify(out, null, 1));
  }
  await browser.close();
})();
