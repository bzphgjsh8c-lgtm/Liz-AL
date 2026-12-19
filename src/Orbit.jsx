import React, {useLayoutEffect, useRef} from 'react';
import {AbsoluteFill, Interactive, interpolate, useCurrentFrame, useVideoConfig} from 'remotion';
import '@fontsource/be-vietnam-pro/700.css';
import '@fontsource/be-vietnam-pro/500.css';
import '@fontsource/ibm-plex-mono/latin-500.css';
import {draw} from './sculpture';

const mono = {fontFamily: 'IBM Plex Mono', fontSize: 24, letterSpacing: 3};
const clamp = {extrapolateLeft:'clamp', extrapolateRight:'clamp'};

function Sculpture({colors}) {
  const frame = useCurrentFrame();
  const {durationInFrames} = useVideoConfig();
  const canvas = useRef(null);
  useLayoutEffect(() => {
    draw(canvas.current.getContext('2d'), frame / durationInFrames, colors);
  }, [frame, durationInFrames, colors]);
  return <canvas ref={canvas} width={1120} height={1080} style={{position:'absolute',right:40}}/>;
}

function Type({title, chapters, colors}) {
  const frame = useCurrentFrame();
  const {durationInFrames, fps} = useVideoConfig();
  const t = frame / durationInFrames;
  const i = Math.floor(t * chapters.length);
  const part = t * chapters.length - i;
  const color = colors[i];
  const opacity = interpolate(part, [0,0.13,0.85,1],[0,1,1,0], clamp);
  return <>
    <Interactive.Div name="Brand" style={{position:'absolute', left:110, top:360,
      fontWeight:700, fontSize:222, lineHeight:1.16, letterSpacing:-17,
      translate: interpolate(frame, [0, fps * 0.65], ['-55px 0px', '0px 0px'], clamp)}}>
      {title}
    </Interactive.Div>
    <div style={{position:'absolute',left:128,top:655,display:'flex',alignItems:'center', gap:30,
      opacity, translate:'0px ' + interpolate(part,[0,0.14,0.85,1],[25,0,0,-25])+'px'}}>
      <span style={{...mono, color, fontSize:32}}>0{i+1}</span>
      <div style={{width:80,height:2,background:color}}/>
      <span style={{fontSize:58,letterSpacing:-2}}>{chapters[i]}</span>
    </div>
    <div style={{position:'absolute',left:128,bottom:95,display:'flex',gap:6,alignItems:'center',height:58}}>
      {Array.from({length:54}, (_,j) => <div key={j} style={{width:4,borderRadius:2,
        background: j/54 <= t ? color : '#555974',
        height:6+Math.abs(Math.sin(j*0.22-t*18)*Math.cos(j*.64+t*26))*46}}/>)}
    </div>
    <div style={{...mono,position:'absolute',bottom:108,right:116,color:'#cdd5ef'}}>
      {String(Math.floor(frame/fps)).padStart(2,'0')} <span style={{color}}>/</span> {String(durationInFrames/fps).padStart(2,'0')} S
    </div>
  </>;
}

export function Orbit(props) {
  const {width,height} = useVideoConfig();
  return <AbsoluteFill style={{background:'#08091a',color:'#f6f5ff',fontFamily:'Be Vietnam Pro',fontWeight:500}}>
    <div style={{position:'absolute',width:1920,height:1080,top:height/2-540,left:width/2-960,
      scale:Math.min(width/1920,height/1080)}}>
      <Sculpture colors={props.colors}/>
      <div style={{...mono,display:'flex',alignItems:'center',gap:24,position:'absolute',top:96,left:122}}>
        <svg width="54" height="54" viewBox="-27 -27 54 54">
          {[0,60,120].map(a => <ellipse key={a} rx="25" ry="10" transform={'rotate('+a+')'}
            fill="none" stroke="#74f4dc" strokeWidth="3"/>)}
        </svg>
        MOTION STUDIES
      </div>
      <Type {...props}/>
    </div>
  </AbsoluteFill>;
}
