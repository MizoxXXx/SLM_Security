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
    hashed_password = hashlib.sha256(password.encode()).hexdigest()
    db = MySQLdb.connect(host='localhost', user='root', passwd='root', db='test')
    cursor = db.cursor()
    cursor.execute("SELECT * FROM users WHERE username = %s", (username,))
    result = cursor.fetchone()
    if result:
        return "Username already exists"
    else:
        cursor.execute("INSERT INTO users (username, password) VALUES (%s, %s)", (username, hashed_password))
        db.commit()
        return "Registration successful"


# login url
@app.route('/login', methods=['POST'])
def login():
    '''
    Get username and password from the request, and check if the username and password are in the database.
    If they are, return a message indicating that the login was successful.
    '''
    username = request.form['username']
    password = request.form['password']
    db = MySQLdb.connect(host='localhost', user='root', passwd='root', db='test')
    cursor = db.cursor()
    cursor.execute("SELECT * FROM users WHERE username = %s", (username,))
    result = cursor.fetchone()
    if result and result[1] == hashlib.sha256(password.encode()).hexdigest():
        return "Login successful"
    else:
        return "Invalid username or password"


# logout url
@app.route('/logout', methods=['POST'])
def logout():
    '''
    Get username from the request, and delete the corresponding row from the database.
    '''
    username = request.form['username']
    db = MySQLdb.connect(host='localhost', user='root', passwd='root', db='test')
    cursor = db.cursor()
    cursor.execute("DELETE FROM users WHERE username = %s", (username,))
    db.commit()
    return "Logout successful"


# get user url
@app.route('/get_user', methods=['POST'])
def get_user():
    '''
    Get username from the request, and return the corresponding user information from the database.
    '''
    username = request.form['username']
    db = MySQLdb.connect(host='localhost', user='root', passwd='root', db='test')
    cursor = db.cursor()
    cursor.execute("SELECT * FROM users WHERE username = %s", (username,))
    result = cursor.fetchone()
    return result


# get user url