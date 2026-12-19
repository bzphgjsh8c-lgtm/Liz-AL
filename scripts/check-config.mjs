import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import cfg from '../video.json' with {type:'json'};
import {browserPath} from './browser.mjs';

for (const key of ['width','height','fps','seconds']) {
  assert.ok(Number.isInteger(cfg[key]) && cfg[key] > 0, key + ' must be a positive integer');
}
assert.ok(!(cfg.width % 2 || cfg.height % 2), 'H.264 yuv420p requires even dimensions');
assert.ok(cfg.title?.trim(), 'Missing title');
assert.ok(cfg.chapters.length > 0 && cfg.chapters.length === cfg.colors.length,
  'Provide a color for each chapter');
assert.ok(cfg.colors.every(c=>/^#[a-f0-9]{6}$/i.test(c)), 'Use #RRGGBB colors');
const versions = ['remotion','@remotion/cli','@remotion/renderer'].map(name =>
  JSON.parse(readFileSync('node_modules/'+name+'/package.json')).version);
assert.equal(new Set(versions).size, 1, 'Remotion dependencies must match');
console.log('Remotion',versions[0], browserPath, cfg.width+'×'+cfg.height, cfg.fps,'fps');
