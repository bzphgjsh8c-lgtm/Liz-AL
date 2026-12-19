import {writeFileSync} from 'node:fs';
import {execFileSync} from 'node:child_process';
import video from '../video.json' with {type:'json'};

// A short original score. Each chapter lasts one bar.
const rate = 48000;
const pcm = Buffer.alloc(4 * rate * video.seconds);
const chords = [[38,57,61,64,66],[33,57,59,61,64],[35,54,57,61,62],[31,55,59,62,69]];
const bar = video.seconds / video.chapters.length;
const tau = Math.PI * 2;
const mix = new Float32Array(pcm.length / 2);
function note(start, midi, volume, decay, pan, attack) {
  const hz = 440 * 2 ** ((midi-69)/12);
  const offset = Math.round(start*rate);
  for (let i=0; i<rate*decay*7 && i+offset<mix.length/2; i++) {
    const t = i/rate;
    const x = hz * tau * t;
    const tone = Math.sin(x) + 0.24*Math.sin(2*x) + 0.13*Math.sin(3.01*x)*Math.exp(-6*t);
    const y = tone * volume * (1-Math.exp(-t/attack)) * Math.exp(-t/decay);
    mix[2*(i+offset)] += y * (1-pan);
    mix[2*(i+offset)+1] += y * (1+pan);
  }
}
for (let k=0; k<video.chapters.length; k++) {
  const [bass,...chord] = chords[k%chords.length];
  note(k*bar,bass,0.38,bar*.44,0,0.015);
  chord.forEach((n,i) => note(k*bar,n,0.095,bar*.54,(i-1.5)/4,0.18));
  [0,2,3,1,2,0].forEach((n,i) => {
    const start = bar * (k + [0,1,2,3.5,5,6][i]/8);
    const pan = i%2 ? .35 : -.35;
    note(start,chord[n]+12,.16,.23,pan,.004);
    note(start+bar*3/16,chord[n]+12,.042,.31,-pan,.008);
  });
}
for (let i=0; i<mix.length; i++) {
  const fade = Math.min(1, (mix.length-i)/(rate*1.2));
  pcm.writeInt16LE(Math.round(26500 * Math.tanh(mix[i]*1.6) * fade),2*i);
}
writeFileSync('out/score.pcm', pcm);
execFileSync('ffmpeg', ['-v','error','-y','-i','out/silent.mp4','-f','s16le','-ar',String(rate),
  '-ac','2','-i','out/score.pcm','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','192k',
  '-movflags','+faststart','out/Liz-AL.mp4'], {stdio:'inherit'});
