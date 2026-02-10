from flask import Flask, render_template, request, redirect, session
from flask_socketio import SocketIO, emit, join_room
from models import db, User, Message

app = Flask(__name__)
app.secret_key = "secretkey"

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///skills.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

# ---------------- ROUTES ---------------- #

@app.route('/search', methods=['GET'])
def search():
    if 'user_id' not in session:
        return redirect('/login')
    users = None
    skill = request.args.get('skill')
    if skill:
        users = User.query.filter(User.skills_have.ilike(f'%{skill}%')).all()
    return render_template('search.html', users=users)
socketio = SocketIO(app)

with app.app_context():
    db.create_all()

# ---------------- ROUTES ---------------- #

@app.route('/')
def home():
    return render_template('home.html')


@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        user = User(
            username=request.form['username'],
            email=request.form['email'],
            password=request.form['password']
        )
        db.session.add(user)
        db.session.commit()
        return redirect('/login')
    return render_template('register.html')


@app.route('/login', methods=['GET', 'POST'])
def login():
    error = None
    if request.method == 'POST':
        user = User.query.filter_by(
            email=request.form['email'],
            password=request.form['password']
        ).first()

        if user:
            session['user_id'] = user.id
            return redirect('/dashboard')
        else:
            error = 'Invalid email or password.'

    return render_template('login.html', error=error)


@app.route('/dashboard', methods=['GET', 'POST'])
def dashboard():
    if 'user_id' not in session:
        return redirect('/login')

    user = User.query.get(session['user_id'])
    if request.method == 'POST':
        user.bio = request.form['bio']
        user.skills_have = request.form['skills_have']
        user.skills_want = request.form['skills_want']
        db.session.commit()
        return redirect(f'/profile/{user.id}')

    return render_template('dashboard.html', user=user)


@app.route('/browse')
def browse():
    if 'user_id' not in session:
        return redirect('/login')

    users = User.query.filter(User.id != session['user_id']).all()
    return render_template('browse.html', users=users)


@app.route('/profile/<int:user_id>')
def profile(user_id):
    if 'user_id' not in session:
        return redirect('/login')

    user = User.query.get(user_id)
    suggestions = []
    if user.skills_want:
        for skill in user.skills_want.split(','):
            skill = skill.strip()
            if skill:
                matches = User.query.filter(User.skills_have.ilike(f'%{skill}%'), User.id != user.id).all()
                suggestions.extend(matches)
    # Remove duplicates
    suggestions = list({u.id: u for u in suggestions}.values())
    return render_template('profile.html', user=user, suggestions=suggestions)


@app.route('/chat/<int:user_id>')
def chat(user_id):
    if 'user_id' not in session:
        return redirect('/login')

    other_user = User.query.get(user_id)
    current_user = session['user_id']

    messages = Message.query.filter(
        ((Message.sender_id == current_user) & (Message.receiver_id == user_id)) |
        ((Message.sender_id == user_id) & (Message.receiver_id == current_user))
    ).order_by(Message.timestamp).all()

    return render_template('chat.html',
                           other_user=other_user,
                           messages=messages,
                           current_user=current_user)


@app.route('/logout')
def logout():
    session.clear()
    return redirect('/')

# ---------------- SOCKET EVENTS ---------------- #

@socketio.on('join')
def on_join(data):
    room = data['room']
    join_room(room)

@socketio.on('send_message')
def handle_message(data):
    room = data['room']
    message = Message(
        sender_id=data['sender_id'],
        receiver_id=data['receiver_id'],
        content=data['message']
    )
    db.session.add(message)
    db.session.commit()

    emit('receive_message', data, room=room)

# ---------------- RUN ---------------- #

if __name__ == '__main__':
    socketio.run(app, debug=True, host='127.0.0.1', port=5050)
