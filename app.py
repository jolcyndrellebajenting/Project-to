from flask import Flask, render_template, url_for, redirect
from wtforms import Form, StringField, SubmitField
from wtforms.validators import DataRequired, Length

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/signup')
def sign_up():
    return render_template('sign-up.html')

@app.route('/login')
def log_in():
    return render_template('sign-in.html')

@app.route('/home')
def home():
    return render_template('home.html')

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/contact')
def contact():
    return render_template('contact.html')

@app.route('/howtoplay')
def how_to_play():
    return render_template('howtoplay.html')

@app.route('/dashboard')
def dashboard():
    return render_template('dashboard.html')

@app.route('/playtime')
def playtime():
    return render_template('playtime.html')


if __name__ == '__main__':
    app.run(debug=True, port=5000)
