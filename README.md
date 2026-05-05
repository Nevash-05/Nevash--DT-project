# Pay Tracker

A modern AI-assisted financial management mobile application built with React Native Expo and Python Flask.

## Features
- **Adaptive Financial Ecosystem:** Fits your life stage (Student, Freelancer, Retiree).
- **What-If Simulator:** Simulates financial impact of large purchases.
- **Dream-to-Plan Engine:** Creates personalized roadmaps to reach financial goals.
- **Financial Health Score:** Analyzes financial habits and scores from 0-100.
- **Offline First:** Automatically falls back to AsyncStorage if Supabase keys are not set.

## Technology Stack
- **Frontend:** React Native, Expo SDK 54, React Navigation, Axios, AsyncStorage
- **Backend:** Python Flask, SQLAlchemy, Supabase
- **Database:** Supabase (PostgreSQL) + Local fallback

## Folder Structure
```
Project DT/
├── backend/                  # Flask REST API
│   ├── app.py                # Main server setup
│   ├── routes/               # API endpoints
│   ├── models/               # SQLAlchemy/Supabase models
│   └── requirements.txt      # Python dependencies
└── frontend/                 # React Native App (Expo)
    ├── App.js                # React Navigation wrapper
    └── src/
        ├── screens/          # Dashboard, Goals, Simulator
        ├── services/         # API and Offline storage integration
```

## How to Run

### 1. Backend (Flask)
```sh
cd backend
python -m venv venv
# On Windows: venv\Scripts\activate
# On Mac/Linux: source venv/bin/activate
pip install -r requirements.txt
python app.py
```
*The backend API will run on http://localhost:5000*

### 2. Frontend (Expo)
```sh
cd frontend
npm install
npx expo start --tunnel
```
*Use Expo Go to scan the QR code and test on your physical device.*

### Offline Fallback Note:
By default, the app will try to hit the backend API (http://10.0.2.2:5000 for Android emulator). If the backend is unreachable or Supabase keys are absent, it will automatically degrade to using localized AsyncStorage for tracking data offline.
