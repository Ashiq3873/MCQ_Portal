from flask import Flask, render_template, request, redirect, session, url_for
from flask_pymongo import PyMongo
import bcrypt
from datetime import datetime

app = Flask(__name__)

app.secret_key = "mysecretkey"

app.config["MONGO_URI"] = "mongodb+srv://AshiqDE:Ashiqkkdi01@ashiqde.cepcb.mongodb.net/mcqdb?appName=AshiqDE&tls=true"

mongo = PyMongo(app)

# ---------------------------------
# Home
# ---------------------------------

@app.route('/')
def home():
    return render_template('index.html')

# ---------------------------------
# Register
# ---------------------------------

@app.route('/register', methods=['GET', 'POST'])
def register():

    if request.method == 'POST':

        name = request.form['name']
        email = request.form['email']
        password = request.form['password']

        existing = mongo.db.users.find_one({
            "email": email
        })

        if existing:
            return "Email already exists"

        hashed = bcrypt.hashpw(
            password.encode('utf-8'),
            bcrypt.gensalt()
        )

        mongo.db.users.insert_one({
            "name": name,
            "email": email,
            "password": hashed,
            "created_at": datetime.utcnow()
        })

        return redirect('/login')

    return render_template('register.html')

# ---------------------------------
# Login
# ---------------------------------

@app.route('/login', methods=['GET', 'POST'])
def login():

    if request.method == 'POST':

        email = request.form['email']
        password = request.form['password']

        user = mongo.db.users.find_one({
            "email": email
        })

        if user:

            if bcrypt.checkpw(
                password.encode('utf-8'),
                user['password']
            ):

                session['user'] = str(user['_id'])
                session['name'] = user['name']

                return redirect('/dashboard')

    return render_template('login.html')

# ---------------------------------
# Dashboard
# ---------------------------------

@app.route('/dashboard')
def dashboard():

    if 'user' not in session:
        return redirect('/login')

    return render_template(
        'dashboard.html',
        name=session['name']
    )

# ---------------------------------
# MCQ Exam
# ---------------------------------

@app.route('/exam')
def exam():

    questions = list(
        mongo.db.questions.aggregate([
            {"$sample": {"size": 10}}
        ])
    )

    return render_template(
        'exam.html',
        questions=questions
    )

# ---------------------------------
# Submit
# ---------------------------------

@app.route('/submit', methods=['POST'])
def submit():

    questions = list(
        mongo.db.questions.find()
    )

    score = 0

    for q in questions:

        selected = request.form.get(
            str(q['_id'])
        )

        if selected == q['answer']:
            score += 1

    mongo.db.results.insert_one({
        "user_id": session['user'],
        "score": score,
        "total": 10,
        "created_at": datetime.utcnow()
    })

    return render_template(
        'result.html',
        score=score
    )

# ---------------------------------
# Logout
# ---------------------------------

@app.route('/logout')
def logout():

    session.clear()

    return redirect('/')

if __name__ == "__main__":
    app.run(debug=True)