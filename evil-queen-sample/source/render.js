const { chromium } = require('playwright');
(async () => {
  const [,, outDir, f0, f1] = process.argv;
  const b = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  const p = await b.newPage({ viewport: { width: 1280, height: 720 } });
  p.on('pageerror', e => console.log('ERR', e.message));
  await p.goto('http://localhost:8765/index.html');
  await p.waitForFunction(() => window.ready === true && window.renderAt, null, { timeout: 60000 });
  const el = await p.$('#wrap');
  for (let f = +f0; f < +f1; f++) {
    await p.evaluate(t => window.renderAt(t), f / 24);
    await el.screenshot({ path: `${outDir}/f_${String(f).padStart(5, '0')}.jpg`, type: 'jpeg', quality: 94 });
    if (f % 200 === 0) console.log('frame', f);
  }
  await b.close();
})();
