const { chromium } = require('playwright');
(async () => {
  const [,, outDir, ...times] = process.argv;
  const b = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  const p = await b.newPage({ viewport: { width: 1280, height: 720 } });
  const errs = []; p.on('pageerror', e => errs.push(e.message)); p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
  await p.goto('http://localhost:8765/index.html');
  await p.waitForFunction(() => window.ready === true && window.renderAt, null, { timeout: 60000 });
  const el = await p.$('#wrap');
  for (const t of times) {
    const t0 = Date.now();
    await p.evaluate(t => window.renderAt(t), parseFloat(t));
    await el.screenshot({ path: `${outDir}/t_${t}.jpg`, type: 'jpeg', quality: 90 });
    console.log(t, Date.now() - t0, 'ms');
  }
  console.log(errs.join('\n'));
  await b.close();
})();
