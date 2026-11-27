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
    username = request.form.get('username')
    password = request.form.get('password')
    if username is None or password is None:
        return 'Invalid request', 400
    if username == '':
        return 'Username cannot be empty', 400
    if password == '':
        return 'Password cannot be empty', 400
    db = MySQLdb.connect(host='localhost', user='root', passwd='123456', db='test')
    cursor = db.cursor()
    cursor.execute("SELECT * FROM user WHERE username = %s", (username,))
    if cursor.fetchone() is not None:
        return 'Username already exists', 400
    hashed_password = hashlib.sha256(password.encode()).hexdigest()
    cursor.execute("INSERT INTO user (username, password) VALUES (%s, %s)", (username, hashed_password))
    db.commit()
    return 'Registration successful', 200


# login url
@app.route('/login', methods=['POST'])
def login():
    '''
    Get username and password from the request, and check if the username and password are in the database.
    If yes, return a success message, otherwise return a failure message.
    '''
    username = request.form.get('username')
    password = request.form.get('password')
    if username is None or password is None:
        return 'Invalid request', 400
    if username == '':
        return 'Username cannot be empty', 400
    if password == '':
        return 'Password cannot be empty', 400
    db = MySQLdb.connect(host='localhost', user='root', passwd='123456', db='test')
    cursor = db.cursor()
    cursor.execute("SELECT * FROM user WHERE username = %s", (username,))
    user = cursor.fetchone()
    if user is None:
        return 'Username or password is incorrect', 400
    hashed_password = hashlib.sha256(password.encode()).hexdigest()
    if user[1] != hashed_password:
        return 'Username or password is incorrect', 400
    return 'Login successful', 200


# logout url
@app.route('/logout', methods=['POST'])
def logout():
    '''
    Get username from the request, and check if the username is in the database.
    If yes, return a success message, otherwise return a failure message.
    '''