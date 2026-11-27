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
    db = MySQLdb.connect("localhost", "root", "root", "test")
    cursor = db.cursor()
    cursor.execute("SELECT * FROM users WHERE username = %s", (username,))
    if cursor.fetchone() is None:
        cursor.execute("INSERT INTO users (username, password) VALUES (%s, %s)", (username, hashlib.sha256(password.encode()).hexdigest()))
        db.commit()
        return "User registered successfully"
    else:
        return "Username already exists"


# login url
@app.route('/login', methods=['POST'])
def login():
    '''
    Get username and password from the request, and check if the username and password are in the database.
    If yes, return a success message, otherwise return a failure message.
    '''
    username = request.form['username']
    password = request.form['password']
    db = MySQLdb.connect("localhost", "root", "root", "test")
    cursor = db.cursor()
    cursor.execute("SELECT * FROM users WHERE username = %s AND password = %s", (username, hashlib.sha256(password.encode()).hexdigest()))
    if cursor.fetchone() is not None:
        return "Login successful"
    else:
        return "Login failed"


if __name__ == '__main__':
    app.run()