import os
from flask import Flask, render_template, request, jsonify, redirect, url_for
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

app = Flask(__name__)
app.secret_key = 'super-secret-key-for-quiz-app'

# Firebase config to be passed to frontend
firebase_config = {
    "apiKey": os.getenv("FIREBASE_API_KEY"),
    "authDomain": os.getenv("FIREBASE_AUTH_DOMAIN"),
    "projectId": os.getenv("FIREBASE_PROJECT_ID"),
    "storageBucket": os.getenv("FIREBASE_STORAGE_BUCKET"),
    "messagingSenderId": os.getenv("FIREBASE_MESSAGING_SENDER_ID"),
    "appId": os.getenv("FIREBASE_APP_ID"),
    "measurementId": os.getenv("FIREBASE_MEASUREMENT_ID")
}

@app.route('/')
def index():
    return redirect(url_for('login'))

@app.route('/dashboard')
def dashboard():
    return render_template('index.html', config=firebase_config)

@app.route('/login')
def login():
    return render_template('login.html', config=firebase_config)

@app.route('/signup')
def signup():
    return render_template('signup.html', config=firebase_config)

@app.route('/admin')
def admin_dashboard():
    return render_template('admin.html', config=firebase_config)

@app.route('/quiz')
def quiz():
    category = request.args.get('category', 'Python')
    return render_template('quiz.html', category=category, config=firebase_config)

@app.route('/result')
def result():
    return render_template('result.html', config=firebase_config)

@app.route('/score_card')
def score_card():
    return render_template('score_card.html', config=firebase_config)

if __name__ == '__main__':
    app.run(debug=True)
