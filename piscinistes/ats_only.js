// Vérifie la publicité Google de chaque domaine via le Centre de transparence des annonces (lecture seule).
// Usage : node ats_only.js sites.json resultats.json
const { chromium } = require('playwright');
const fs = require('fs');
const [, , sitesFile, outFile] = process.argv;
const sites = JSON.parse(fs.readFileSync(sitesFile, 'utf8'));
const out = fs.existsSync(outFile) ? JSON.parse(fs.readFileSync(outFile, 'utf8')) : {};
const num = t => { if (/Aucune annonce trouvée/.test(t)) return 0;
  const m = t.match(/(~?\s?\d[\d\s.,]*\s?[kK]?)\s*annonces?\b/); return m ? m[1].replace(/\s/g, '') : '?'; };
(async () => {
  const b = await chromium.launch(); const p = await (await b.newContext({ locale: 'fr-FR' })).newPage();
  for (const [siren, url] of Object.entries(sites)) {
    if (out[siren]) continue;
    const domain = url.replace(/^https?:\/\/(www\.)?/, '').split('/')[0];
    const r = { url, domain };
    for (const [k, q] of [['total', ''], ['j30', '&preset-date=Last+30+days']]) {
      try {
        await p.goto(`https://adstransparency.google.com/?region=FR&domain=${domain}${q}`, { waitUntil: 'networkidle', timeout: 45000 });
        await p.waitForTimeout(+(process.env.ATS_WAIT || 3500));
        const t = (await p.innerText('body')).replace(/\s+/g, ' ');
        r[k] = num(t);
        if (k === 'total') { const adv = [...t.matchAll(/([A-Za-zÀ-ÿ0-9&' .\-]{3,60}) Validé/g)].map(x => x[1].replace(/^.*?(arrow_drop_down|videocam|down)\s*/, '').trim());
                             r.annonceurs = [...new Set(adv)].slice(0, 3).join(' / '); }
        if (k === 'total' && r.total === 0) { r.j30 = 0; break; }
      } catch (e) { r[k] = 'erreur'; }
    }
    out[siren] = r; fs.writeFileSync(outFile, JSON.stringify(out, null, 1));
    console.log(siren, domain, r.total, '/30j', r.j30, '|', r.annonceurs || '');
  }
  await b.close();
})();
