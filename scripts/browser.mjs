import {existsSync} from 'node:fs';
import {chromium} from 'playwright';

export const browserPath = process.env.CHROME_PATH || [
  '/usr/bin/chromium',
  '/usr/bin/google-chrome',
  chromium.executablePath(),
].find(path => existsSync(path));
if (!browserPath || !existsSync(browserPath)) {
  throw new Error('Set CHROME_PATH to Chromium or run npx playwright install chromium');
}
