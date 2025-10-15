import React from 'react';
import ReactPlayer from 'react-player';

function VideoPlayer() {
  const demoStream = 'https://test-streams.mux.dev/x36xhzz/x36xhzz.m3u8'; // placeholder HLS demo

  return (
    <div>
      <h2>Live Video</h2>
      <ReactPlayer url={demoStream} controls={true} width="600px" height="400px" />
    </div>
  );
}

export default VideoPlayer;
