import React from 'react';
import {Composition, registerRoot} from 'remotion';
import {Orbit} from './Orbit';
import video from '../video.json';

const Root = () => (
  <Composition id="Orbit" component={Orbit} width={video.width} height={video.height}
    fps={video.fps} durationInFrames={video.seconds * video.fps}
    defaultProps={{title: video.title, chapters: video.chapters, colors: video.colors}} />
);
registerRoot(Root);
