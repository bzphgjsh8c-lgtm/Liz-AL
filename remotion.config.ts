import {Config} from '@remotion/cli/config';
import {browserPath} from './scripts/browser.mjs';

Config.setBrowserExecutable(browserPath);
Config.setConcurrency(Number(process.env.RENDER_JOBS || 2));
Config.setCodec('h264');
Config.setPixelFormat('yuv420p');
Config.setColorSpace('bt709');
Config.setCrf(16);
Config.setJpegQuality(96);
Config.setOverwriteOutput(true);
