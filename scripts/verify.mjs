import assert from 'node:assert/strict';
import {execFileSync as run} from 'node:child_process';
import config from '../video.json' with {type:'json'};

const execFileSync = (bin, args, options) => run(bin, args, {stdio:['ignore','pipe','inherit'], ...options});
const file = 'out/Liz-AL.mp4';
const {streams} = JSON.parse(execFileSync('ffprobe', [
  '-v','error','-show_streams','-of','json',file
]));
const video = streams.find(s=>s.codec_type==='video');
const audio = streams.find(s=>s.codec_type==='audio');
assert.deepEqual([video.width,video.height,video.codec_name,video.pix_fmt],
  [config.width,config.height,'h264','yuv420p']);
assert.equal(video.avg_frame_rate, config.fps+'/1');
assert.equal(video.r_frame_rate, config.fps+'/1');
assert.equal(Number(video.duration), config.seconds);
assert.equal(Number(video.nb_frames), config.fps * config.seconds);
assert.deepEqual([audio.codec_name, audio.channels, audio.sample_rate], ['aac',2,'48000']);
assert.ok(Math.abs(Number(audio.duration)-config.seconds)<0.025);
// Decode both streams and ensure frames actually change.
const hashes = execFileSync('ffmpeg',['-v','error','-xerror','-i',file,
  '-vf','scale=64:36,format=gray','-an','-f','framemd5','-'], {encoding:'utf8'})
  .trim().split('\n').filter(s=>!s.startsWith('#')).map(s=>s.split(',').at(-1));
assert.equal(hashes.length, Number(video.nb_frames));
assert.ok(new Set(hashes).size > hashes.length * 0.95, 'Duplicated video frames');
const audioBytes = execFileSync('ffmpeg',['-v','error','-xerror','-i',file,
  '-vn','-ac','1','-ar','8000','-f','s16le','-'], {maxBuffer:64*1024*1024});
assert.ok(new Int16Array(audioBytes.buffer,audioBytes.byteOffset,audioBytes.length/2)
  .some(n=>Math.abs(n)>1000), 'Audio is silent');
console.log(file, video.width+'×'+video.height, video.avg_frame_rate, 'fps,',
  hashes.length, 'frames,', new Set(hashes).size,'unique,',video.duration,'s, H.264 + AAC stereo OK');
