import React from 'react';
import VideoPlayer from './components/VideoPlayer';
const OverlayManager = () => <div>OverlayManager Test</div>;


function App() {
  return (
    <div style={{ padding: '20px', fontFamily: 'Arial, sans-serif' }}>
      <h1>RTSP Livestream with Overlays</h1>
      <VideoPlayer />
      <OverlayManager />
    </div>
  );
}

export default App;
