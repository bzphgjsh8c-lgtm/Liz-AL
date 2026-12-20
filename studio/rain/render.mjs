import {chromium} from 'playwright';
import {browserPath} from '../../scripts/browser.mjs';
import {spawn} from 'node:child_process';
import {once} from 'node:events';
import {readFileSync, writeFileSync, mkdirSync, renameSync} from 'node:fs';
import {fileURLToPath} from 'node:url';
import {resolve} from 'node:path';
process.chdir(fileURLToPath(new URL('.', import.meta.url)));
const out = resolve('../../out/rain');
mkdirSync(out, {recursive:true});
const stills=process.argv.slice(2).map(Number);
const browser=await chromium.launch({executablePath:browserPath,headless:true,args:['--disable-gpu','--disable-dev-shm-usage']});
let enc;
try {
  const page=await browser.newPage();
  await page.route('**/*', route=>route.abort());
  await page.setContent('<!doctype html><meta charset="utf-8"><canvas width="1920" height="1080"></canvas><img src="data:image/png;base64,'+readFileSync('seoul.png','base64')+'">');
  await page.evaluate(async()=>{await document.images[0].decode(); await document.fonts.ready;});
  const errors=[];
  page.on('pageerror',e=>errors.push(e));
  for(const file of ['stage.js','walk.js','glass.js','faces.js','cut.js'])
    await page.addScriptTag({content:readFileSync(file,'utf8')});
  if(errors.length)throw errors[0];
  const frames=stills.length?stills:Array.from({length:480},(_,i)=>i);
  let finished;
  if(!stills.length){
    enc=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-framerate','24','-vcodec','mjpeg','-threads','1','-i','pipe:0','-i',out+'/score.wav','-vf','scale=in_range=pc:out_range=tv:in_color_matrix=bt601:out_color_matrix=bt709,format=yuv420p,setparams=colorspace=bt709:color_primaries=bt709:color_trc=bt709','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-preset','fast','-threads','2','-crf','18','-c:a','aac','-b:a','224k','-movflags','+faststart','-metadata','title=Sau cơn mưa · 비가 그친 뒤',out+'/temp.mp4'],{stdio:['pipe','inherit','inherit']});
    finished=once(enc,'close');
  }
  for(const f of frames){
    if(!Number.isInteger(f)||f<0||f>=480)throw Error('Frame must be 0–479');
    const data=await page.evaluate(n=>{film(n/24);return document.querySelector('canvas').toDataURL('image/jpeg',.98).split(',')[1]},f);
    const b=Buffer.from(data,'base64');
    if(stills.length)writeFileSync(out+'/f'+f+'.jpg',b);
    else if(!enc.stdin.write(b)) await once(enc.stdin,'drain');
    if(f%48===0)console.log(f,' / 480');
  }
  if(enc){enc.stdin.end();if((await finished)[0]!==0)throw Error('encode');renameSync(out+'/temp.mp4',out+'/sau-con-mua.mp4');}
}finally{await browser.close();if(enc?.exitCode===null)enc.kill();}
