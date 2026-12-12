// Quick typography check: node snap.js <project dir> <out prefix> t1 t2 ... (seeks the GSAP timeline; video frames approximate)
const { chromium } = require('playwright'); const path = require('path');
(async () => {
  const [dir, out, ...ts] = process.argv.slice(2);
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  await p.addInitScript(() => { window.__timelines = {}; });
  await p.goto('file://' + path.resolve(dir, 'index.html')); await p.waitForTimeout(1500);
  for (const t of ts) {
    await p.evaluate(async (t) => { window.__timelines.main.seek(+t); for (const v of document.querySelectorAll('video')) {
      const s = +v.dataset.start, d = +v.dataset.duration; v.style.visibility = (t >= s && t < s + d) ? 'visible' : 'hidden';
      if (t >= s && t < s + d) { v.currentTime = t - s; await new Promise(r => { v.onseeked = r; setTimeout(r, 800); }); } } }, t);
    await p.screenshot({ path: `${out}-${t}.jpg`, quality: 70, type: 'jpeg' });
  }
  await b.close();
})();
