RTSP Livestream Overlay App
 Project Overview

This Full Stack web application allows users to view a livestream video from an RTSP URL and add custom overlays such as text or logos on top of the video. Users can control playback (Play, Pause, Volume) and manage overlay settings using a backend Flask API.

 Features

 Livestream Player: Plays RTSP or demo video stream

 Custom Overlays: Add, move, and edit text/logo overlays

CRUD Operations: Manage overlays using a Flask + MongoDB backend
 Frontend: React with responsive UI

 Backend: Python Flask REST API

 Database: MongoDB

 Tech Stack
Layer	Technology
Frontend	React, Axios, React Player
Backend	Python (Flask)
Database	MongoDB
Streaming	RTSP / HLS (Browser Compatible)
 Setup Instructions
 Backend Setup

Navigate to backend folder:

cd backend


Create virtual environment:

python -m venv venv

Activate environment:

Windows:

venv\Scripts\activate


Mac/Linux:

source venv/bin/activate


Install dependencies:

pip install -r requirements.txt


Start backend server:

python app.py

The Flask server will run at:

http://127.0.0.1:5000/

 Frontend Setup

Navigate to frontend folder:

cd frontend


Install required packages:

npm install


Start the React app:

npm start


Open your browser at:

http://localhost:3000

 How to Use

Open the frontend app in your browser.

Enter your RTSP stream URL (or use demo video provided).

Click Play to start the livestream.

Use Overlay Manager to:

 Add overlays (text or logo)

 Edit overlay position, size, and text

 Delete unwanted overlays

All overlay data is saved through backend CRUD APIs.

🧾 API Documentation

Full backend API documentation is available here:
 API_DOCUMENTATION.md

 Folder Structure
rtsp-overlay-app/
│
├── backend/
│   ├── app.py
│   ├── routes/
│   │   └── overlays.py
│   ├── requirements.txt
│   ├── API_DOCUMENTATION.md
│   └── venv/
│
└── frontend/
    ├── src/
    │   ├── components/
    │   │   ├── VideoPlayer.jsx
    │   │   └── OverlayManager.jsx
    │   ├── App.jsx
    │   └── index.js
    ├── package.json
    └── README.md

📄 Deliverables

Code Repo: This repository
 API Documentation: CRUD endpoints for overlays
 User Documentation: Instructions to set up, run, and use app

 Future Improvements

Convert RTSP → HLS in backend for smoother browser playback

Add drag-and-drop overlay positioning

Support for multiple video streams
Add user authentication for saved sessions

 Author

Developed by  (Bhavya Sri)
Flask | React | MongoDB | Full Stack Developer
