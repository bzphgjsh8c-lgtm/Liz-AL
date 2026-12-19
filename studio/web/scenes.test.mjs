import {expect, test} from 'vitest';
import {scenes, shotRange} from './app/scenes.mjs';

test.each([24, 30, 60])('no overlapping or missing frames at %i fps', fps => {
  const durations = scenes.map(s => s.seconds);
  const ranges = durations.map((_, i) => shotRange(durations, i, fps));
  expect(ranges[0][0]).toBe(0);
  expect(ranges.at(-1)[1]).toBe(19 * fps - 1);
  for (const [i, [first, last]] of ranges.entries()) {
    expect(last - first + 1).toBe(durations[i] * fps);
    if (i) expect(first).toBe(ranges[i - 1][1] + 1);
  }
});

test('editing the opening moves the next cut', () => {
  expect(shotRange([3, 8, 6], 1, 24)).toEqual([72, 263]);
});

test('reject non-integer durations or invalid frames', () => {
  expect(() => shotRange([1.25], 0, 24)).toThrow(RangeError);
  expect(() => shotRange([1], 1, 24)).toThrow(RangeError);
  expect(() => shotRange([1], 0, 0)).toThrow(RangeError);
});
