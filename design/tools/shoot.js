// usage: node shoot.js <site dir>  -> writes <site>/thumbs/{Dark,Light}/<name>.png (full size, resized later by thumbs.py)
const { chromium } = require('playwright'); const fs = require('fs');
(async () => {
  const dir = process.argv[2]; const man = JSON.parse(fs.readFileSync(dir + '/manifest.json'));
  const b = await chromium.launch(); const errs = [];
  for (const theme of ['Dark', 'Light']) {
    fs.mkdirSync(`${dir}/thumbs/${theme}`, { recursive: true });
    const p = await b.newPage({ viewport: { width: 390, height: 844 } });
    p.on('pageerror', (e) => errs.push(theme + ' ' + p.url().split('/').pop() + ' ' + e.message));
    for (const s of man.screens) {
      await p.goto(`file://${dir}/${s.name}.html?theme=${theme}&thumb=1`); await p.waitForTimeout(30);
      await p.locator('x-dc > div').screenshot({ path: `${dir}/thumbs/${theme}/${s.name}.png` });
    }
    await p.close();
  }
  await b.close(); console.log('shots done', errs.length ? errs.slice(0, 5) : 'no errors');
})();
