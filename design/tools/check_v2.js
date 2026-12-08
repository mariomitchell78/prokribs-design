// usage: node check_v2.js <site dir> <shots dir> [onlyNew=1] [names,comma]
const { chromium } = require('playwright'); const fs = require('fs');
(async () => {
  const [dir, out, onlyNew, only] = process.argv.slice(2);
  const man = JSON.parse(fs.readFileSync(dir + '/manifest.json'));
  let list = man.screens.filter((s) => onlyNew !== '1' || s.new).map((s) => s.name);
  if (only) list = only.split(',');
  fs.mkdirSync(out, { recursive: true });
  const b = await chromium.launch(); const errs = []; let problems = 0;
  for (const theme of ['Dark', 'Light']) {
    const p = await b.newPage({ viewport: { width: 1000, height: 960 } });
    p.on('pageerror', (e) => errs.push(theme + ' ' + p.url().split('/').pop() + ' ' + e.message));
    for (const n of list) {
      await p.goto('file://' + dir + '/' + n + '.html?theme=' + theme); await p.waitForTimeout(40);
      const r = await p.evaluate(() => { const h = document.querySelector('x-dc'); const root = h && h.firstElementChild; if (!root) return { missing: true };
        const rb = root.getBoundingClientRect();
        const scrolls = (k) => { for (let a = k.parentElement; a && a !== root; a = a.parentElement) { const o = getComputedStyle(a).overflowX; if (o === 'auto' || o === 'scroll') return true; } return false; };
        const over = Array.from(root.querySelectorAll('*')).filter((k) => { const bb = k.getBoundingClientRect(); return bb.height > 0 && bb.width > 0 && (bb.bottom > rb.bottom + 1 || bb.right > rb.right + 1) && !k.closest('[role=dialog]') && !scrolls(k); }).map((k) => (k.innerText || k.tagName).slice(0, 30));
        const dead = Array.from(root.querySelectorAll('[data-pk-wired=missing]')).map((k) => (k.innerText || k.getAttribute('aria-label') || '?').trim().slice(0, 30));
        return { dead, vis: h.style.visibility, holes: (h.innerText.match(/\{\{/g) || []).length, over: over.slice(0, 3), nOver: over.length }; });
      if (r.missing || r.vis !== 'visible' || r.holes || r.nOver || (r.dead && r.dead.length)) { problems++; console.log('PROBLEM', theme, n, JSON.stringify(r)); }
      if (theme === 'Dark') await p.locator('x-dc > div').screenshot({ path: `${out}/${n}.png` });
    }
    await p.close();
  }
  if (problems) process.exitCode = 1;
  console.log('checked', list.length, 'x2 · problems', problems, '· errors', errs.length ? errs.slice(0, 10) : 'none'); await b.close();
})();
