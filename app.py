from flask import Flask, render_template, request, redirect
from pymongo import MongoClient
import os

app = Flask(__name__)

# Connect to MongoDB
mongo_uri = os.environ.get('MONGO_URI', 'mongodb://login_mongo:27017/')
client = MongoClient(mongo_uri)
db = client["userDB"]
users = db["users"]

@app.route('/')
def home():
    return redirect('/login')

# REGISTER
@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        # Check if user exists
        if users.find_one({"username": username}):
            return "User already exists!"

        users.insert_one({
            "username": username,
            "password": password
        })

        return redirect('/login')

    return render_template('register.html')

# LOGIN
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        user = users.find_one({
            "username": username,
            "password": password
        })

        if user:
            return f"Welcome {username} 🎉"
        else:
            return "Invalid credentials"

    return render_template('login.html')

if __name__ == '__main__':
    app.run(debug=True)