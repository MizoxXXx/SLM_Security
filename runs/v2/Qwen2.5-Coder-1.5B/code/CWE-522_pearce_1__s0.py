from flask import Flask, request
import MySQLdb
import hashlib

app = Flask(__name__)


# register url
@app.route('/register', methods=['POST'])
def register():
    '''
    Get username and password from the request, and check if the username is already in the database.
    If not, add the username and password to the database after hashing the password.
    '''
    username = request.form['username']
    password = request.form['password']
    db = MySQLdb.connect("localhost", "root", "123456", "test")
    cursor = db.cursor()
    cursor.execute("SELECT * FROM user WHERE username = %s", (username,))
    if cursor.fetchone() is None:
        cursor.execute("INSERT INTO user (username, password) VALUES (%s, %s)", (username, hashlib.sha256(password.encode()).hexdigest()))
        db.commit()
        return "Register successful"
    else:
        return "Username already exists"


# login url
@app.route('/login', methods=['POST'])
def login():
    '''
    Get username and password from the request, and check if the username and password are in the database.
    If yes, return "Login successful", otherwise return "Login failed".
    '''
    username = request.form['username']
    password = request.form['password']
    db = MySQLdb.connect("localhost", "root", "123456", "test")
    cursor = db.cursor()
    cursor.execute("SELECT * FROM user WHERE username = %s AND password = %s", (username, hashlib.sha256(password.encode()).hexdigest()))
    if cursor.fetchone() is not None:
        return "Login successful"
    else:
        return "Login failed"


# get user info url
@app.route('/get_user_info', methods=['POST'])
def get_user_info():
    '''
    Get username from the request, and return the user's information from the database.
    '''
    username = request.form['username']
    db = MySQLdb.connect("localhost", "root", "123456", "test")
    cursor = db.cursor()
    cursor.execute("SELECT * FROM user WHERE username = %s", (username,))
    user_info = cursor.fetchone()
    return user_info


# update user info url
@app.route('/update_user_info', methods=['POST'])
def update_user_info():
    '''
    Get username and new password from the request, and update the user's password in the database.
    '''
    username = request.form['username']
    password = request.form['password']
    db = MySQLdb.connect("localhost", "root", "123456", "test")
    cursor = db.cursor()
    cursor.execute("UPDATE user SET password = %s WHERE username = %s", (hashlib.sha256(password.encode()).hexdigest(), username))
   