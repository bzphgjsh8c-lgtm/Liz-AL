import React, {useLayoutEffect, useRef} from 'react';
import {AbsoluteFill, Composition, Img, registerRoot, staticFile, useCurrentFrame} from 'remotion';
import '@fontsource/be-vietnam-pro/500.css';

const width = 1280, height = 536, river = 339;

// Seeded scenery keeps the same lights on when frames render out of order.
function rng() {
  let state = 1988;
  return () => ((state = Math.imul(1664525, state) + 1013904223 >>> 0) / 2**32);
}

function skyline(night) {
  const layer = document.createElement('canvas');
  layer.width = width; layer.height = river;
  const ctx = layer.getContext('2d'), random = rng();
  const sky = ctx.createLinearGradient(0, 0, 0, river);
  sky.addColorStop(0, night ? '#061326' : '#172344');
  sky.addColorStop(.56, night ? '#183954' : '#81557a');
  sky.addColorStop(.95, night ? '#836278' : '#ffaf75');
  ctx.fillStyle = sky;
  ctx.fillRect(0,0,width,river);
  for (let i = 0; i < 230; i++) {
    ctx.fillStyle = 'rgba(255,241,205,' + random()*.42 + ')';
    ctx.fillRect(random()*width, random()*220, 1.35, 1.35);
  }
  ctx.shadowColor = '#ffca8f';
  ctx.shadowBlur = 46;
  ctx.beginPath();
  ctx.arc(958, night ? 103 : 213, night ? 23 : 51, 0, 2*Math.PI);
  ctx.fillStyle = night ? '#fff5d9' : '#ffd393';
  ctx.fill();
  ctx.shadowBlur = 0;

  for (let i = 0; i < 3; i++) {
    ctx.fillStyle = ['#30274b53','#1624428f','#122037'][i];
    ctx.beginPath(); ctx.moveTo(0,river);
    for (let x=0; x<=width; x+=4) {
      const ridge = 263+i*20 - 69*Math.exp(-(((x-297)/148)**2)) +
        17*Math.sin(x/94+i*2) + 5*Math.sin(x/33) + random()*3;
      ctx.lineTo(x,ridge);
    }
    ctx.lineTo(width,river);
    ctx.fill();
  }
  // An observation tower on the ridge.
  ctx.fillStyle = '#112137';
  ctx.fillRect(294,146,8,100);
  ctx.fillRect(282,132,32,18);
  ctx.fillRect(287,126,22,7);
  ctx.fillRect(296,69,4,60);
  ctx.fillStyle = '#ff9572';
  for (const y of [70,89,107,127,145]) ctx.fillRect(296,y,4,3);
  for (let x=284; x<314; x+=4) ctx.fillRect(x,137,2,5);

  for (let row=0; row<3; row++) {
    let x = 0;
    while (x<width) {
      const w = 16+Math.floor(random()*48);
      const top = Math.round(river - 25 - (94 - row*33)*random());
      ctx.fillStyle = ['#37334b','#1c273e','#0d1a2b'][row];
      ctx.fillRect(x,top,w,river-top);
      ctx.fillRect(x+4,top-5,w*.42,6);
      for (let j=top+5; j<river; j+=6) {
        for (let k=x+3; k<x+w-2; k+=5) {
          if (random()>.5) continue;
          ctx.fillStyle = ['#ffbe7d','#bbecf6','#7c8daf','#ff9967'][Math.floor(random()*4)];
          ctx.globalAlpha = .18+random()*.79;
          ctx.fillRect(k,j,2.2,2);
        }
      }
      ctx.globalAlpha = 1;
      x += w+random()*3;
    }
  }
  return layer;
}

function drawBridge(ctx, secs, night) {
  ctx.fillStyle = '#07121f';
  ctx.fillRect(0, 362, width, 12);
  for (let x=-76; x<width; x+=208) {
    ctx.fillRect(x, 370, 16, 70);
    ctx.fillRect(x-10,370,36,11);
    ctx.strokeStyle = '#081623';
    ctx.lineWidth = 4;
    ctx.beginPath();
    ctx.moveTo(x,409);
    ctx.bezierCurveTo(x+45,356,x+167,356,x+216,409);
    ctx.stroke();
    ctx.fillStyle='#ffbb7e';
    ctx.fillRect(x+4,364,9,3);
    ctx.fillStyle='#07121f';
  }
  if (!night) {
    const head = -10 + secs*460;
    for (let i=0; i<7; i++) {
      const x = head-i*145;
      ctx.fillStyle='#142535';
      ctx.beginPath();
      ctx.roundRect(x,324,143,37,[6,i ? 6 : 26,4,4]); ctx.fill();
      ctx.fillStyle='#b66f58'; ctx.fillRect(x,350,140,3);
      ctx.fillStyle='#ffce87';
      ctx.shadowColor='#ff9c5a'; ctx.shadowBlur=6;
      for (let j=0; j<9; j++) ctx.fillRect(x+5+14*j,333,10,12);
      if (!i) ctx.fillRect(x+137,348,6,5);
      ctx.shadowBlur=0;
    }
  }
}

function Window({frame}) {
  const canvas = useRef();
  const night = frame>=144;
  const city = React.useMemo(() => skyline(night), [night]);
  useLayoutEffect(() => {
    const t=frame/24, ctx=canvas.current.getContext('2d'), random=rng();
    ctx.drawImage(city,0,0);
    ctx.fillStyle='#081a2c'; ctx.fillRect(0,river,width,height-river);
    ctx.globalAlpha=.61;
    for(let y=river; y<height; y+=2) {
      const offset = (y-river)/197;
      const drift = 14*Math.sin(y*.34+4*t)+8*Math.sin(y*3.2-5*t);
      ctx.drawImage(city,20+drift*.6,river-3-offset*132,1240,2,0,y,width,2);
    }
    ctx.globalAlpha=1;
    for(let i=0;i<1250;i++) {
      const x=random()*width, y=river+random()*197;
      ctx.fillStyle = Math.abs(x-958)<36 ? '#ffcca982' : '#9ad2f524';
      ctx.fillRect(x+5*Math.sin(y+t*2),y,random()*14,1);
    }
    drawBridge(ctx,t,night);
    ctx.strokeStyle='#dbeafe3d'; ctx.lineWidth=.9;
    ctx.beginPath();
    for(let i=0;i<780;i++) {
      const speed=240+random()*420;
      const x=(random()*1440+1440-t*speed*.12)%1440;
      const y=(random()*550+t*speed)%550;
      ctx.moveTo(x,y); ctx.lineTo(x-1,y+speed*.016);
    }
    ctx.stroke();
  }, [frame,city,night]);
  return <canvas width={width} height={height} ref={canvas}/>;
}

const clamp = n => Math.max(0,Math.min(1,n));
function LastTrain() {
  const frame=useCurrentFrame();
  const token = frame>=72 && frame<144;
  return <AbsoluteFill style={{background:'#070e1b'}}>
    {token ? <>
      <Img src={staticFile('grade.png')} style={{width, height,objectFit:'cover',
        scale:1+(frame-72)*.0012, transformOrigin:'64% 55%'}}/>
      <AbsoluteFill style={{background:'linear-gradient(105deg,#13264599,transparent 40%,#07122b66)',
        translate:(frame-111)*22+'px 0px', width:width*3, left:-width}}/>
    </> : <Window frame={frame}/>}
    <AbsoluteFill style={{background:'radial-gradient(ellipse, transparent 42%, #00091680 105%)'}}/>
    {frame>=144 && <AbsoluteFill style={{textAlign:'center',color:'#fff6e4',
      paddingTop:47, textShadow:'0 4px 12px #080f21',opacity:clamp((frame-149)/22)}}>
      <div style={{font:'bold 100px "Noto Serif CJK KR"', letterSpacing:20,paddingLeft:20}}>막차</div>
      <div style={{font:'500 19px "Be Vietnam Pro"',letterSpacing:7}}>CHUYẾN TÀU CUỐI</div>
    </AbsoluteFill>}
    <AbsoluteFill style={{background:'#030818', opacity:1-clamp(Math.min((frame+1)/10,(239-frame)/18))}}/>
  </AbsoluteFill>;
}
registerRoot(() => <Composition id="LastTrain" component={LastTrain} width={width}
  height={height} durationInFrames={240} fps={24}/>);
