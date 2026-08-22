# Smart Reuse Platform

A Flask web app for exchanging skills and connecting with people who can help.

## Features

- User registration and login
- Skill profiles with bio, skills offered, and skills wanted
- Search and browse users
- Skill-based profile suggestions
- Real-time messaging with Flask-SocketIO

## Run locally

```powershell
.venv\Scripts\Activate.ps1
pip install flask flask-sqlalchemy flask-socketio
python app.py
```

Open http://127.0.0.1:5050 in a browser.

The SQLite database is created automatically on first run.
