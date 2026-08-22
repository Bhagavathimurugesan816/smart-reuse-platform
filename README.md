# Smart Reuse Platform

A Flask-based platform for sharing skills and connecting users who can help each other learn.

## Features

- User registration and login
- User profiles with bios, skills offered, and skills wanted
- Browse and search for users by skill
- Skill-based profile suggestions
- Real-time one-to-one messaging
- SQLite database for users and messages

## Project Structure

```
smart-reuse-platform/
├── app.py
├── models.py
├── README.md
├── static/
│   ├── css/
│   │   └── style.css
│   └── js/
│       └── chat.js
└── templates/
	├── base.html
	├── browse.html
	├── chat.html
	├── dashboard.html
	├── home.html
	├── items.html
	├── login.html
	├── profile.html
	├── register.html
	└── search.html
```

## Tech Stack

- Python
- Flask
- Flask-SQLAlchemy
- Flask-SocketIO
- SQLite
- HTML, CSS, and JavaScript

## Installation

1. Clone the repository:

```powershell
git clone https://github.com/Bhagavathimurugesan816/smart-reuse-platform.git
cd smart-reuse-platform
```

2. Create and activate a virtual environment:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

3. Install dependencies:

```powershell
pip install flask flask-sqlalchemy flask-socketio
```

## Run the App

```powershell
python app.py
```

Open the app at:

```
http://127.0.0.1:5050/
```

## How it Works

- Register an account and log in.
- Add a bio, skills offered, and skills wanted to your dashboard.
- Browse or search for users by skill.
- View profiles and suggested skill matches.
- Open a profile chat to send real-time messages.

## Database

The app uses SQLite and creates the database tables automatically when it starts.

## Notes

- This project is intended for educational and prototype use.
- Passwords are stored directly in the current database model and should be hashed before production use.
