import React from 'react';
import {AbsoluteFill, Composition, Img, registerRoot, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';
import '@fontsource/ibm-plex-mono/latin-500.css';

function Scan() {
  const frame = useCurrentFrame();
  const {durationInFrames} = useVideoConfig();
  const position = 50 - 50 * Math.cos(2 * Math.PI * frame / durationInFrames);
  return <AbsoluteFill style={{background:'#071322',color:'#d2fff8',font:'500 18px IBM Plex Mono'}}>
    <Img src={staticFile('base.png')} style={{position:'absolute',width:'100%'}}/>
    <Img src={staticFile('scan.png')} style={{position:'absolute',width:'100%',
      clipPath:'inset(0 '+(100-position)+'% 0 0)'}}/>
    <div style={{position:'absolute',left:position+'%',top:35,bottom:35,width:2,
      background:'#9bffed',boxShadow:'0 0 16px 3px #56ffdf99'}}/>
    <div style={{position:'absolute',top:18,left:32,letterSpacing:3}}>LIZ-AL / VISION</div>
    <div style={{position:'absolute',bottom:18,right:32,color:'#81f0df'}}>
      EDGE MAP · {Math.round(position)}%
    </div>
  </AbsoluteFill>;
}

registerRoot(() => <Composition id="Vision" component={Scan} width={960} height={540}
  fps={30} durationInFrames={120}/>);
