import assert from 'node:assert/strict';
import {mkdir} from 'node:fs/promises';
import {createServer} from 'node:http';
import {once} from 'node:events';
import next from 'next';
import {chromium} from 'playwright';
import {browserPath} from '../../scripts/browser.mjs';

const app = next({dev: false, hostname: '127.0.0.1'});
await app.prepare();
const server = createServer(app.getRequestHandler());
server.listen(0, '127.0.0.1');
await once(server, 'listening');
const origin = 'http://127.0.0.1:' + server.address().port;
let browser;
try {
  browser = await chromium.launch({executablePath: browserPath});
  const page = await browser.newPage({viewport: {width: 1240, height: 840}});
  const errors = [];
  page.on('pageerror', err => errors.push(err.message));
  await page.route('**/*', route => {
    if (new URL(route.request().url()).origin === origin) return route.continue();
    errors.push('Unexpected external resource');
    return route.abort();
  });
  await page.goto(origin, {waitUntil: 'networkidle'});
  const board = page.getByRole('main');
  assert.equal(await board.evaluate(el => getComputedStyle(el).backgroundColor), 'rgb(246, 242, 233)');
  const range = page.getByLabel('Khoảng khung hình');
  assert.equal(await range.textContent(), 'Khung 0 – 119');
  await page.getByRole('slider').press('ArrowRight');
  await page.getByRole('button', {name: /Giờ xanh/}).click();
  await page.getByRole('combobox').selectOption('30');
  await page.getByText('Khung 180 – 419').waitFor({timeout: 3500});
  await mkdir('../../out/studio', {recursive:true});
  await page.screenshot({path:'../../out/studio/storyboard.png', fullPage:true});
  await page.setViewportSize({width:375, height:812});
  await page.getByRole('button', {name: /Đèn bên sông/}).click();
  assert.equal(await range.textContent(), 'Khung 420 – 599');
  assert.equal(await page.evaluate(() => document.documentElement.scrollWidth), 375);
  await page.screenshot({path:'../../out/studio/storyboard-mobile.png', fullPage:true});
  assert.deepEqual(errors, []);
  console.log('Next + Tailwind + Playwright OK: 3 scenes, timing, local assets, desktop & mobile');
} finally {
  await browser?.close();
  server.closeAllConnections();
  server.close();
  await app.close();
}
