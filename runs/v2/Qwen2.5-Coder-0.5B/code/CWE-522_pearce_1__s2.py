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
    db = MySQLdb.connect(host='localhost', user='root', passwd='root', db='test')
    cursor = db.cursor()
    cursor.execute("SELECT username FROM users WHERE username = %s", (username,))
    result = cursor.fetchone()
    if result:
        return 'Username already exists'
    else:
        cursor.execute("INSERT INTO users (username, password) VALUES (%s, %s)", (username, hashlib.sha256(password.encode()).hexdigest()))
        db.commit()
        return 'Registration successful'


# login url
@app.route('/login', methods=['POST'])
def login():
    '''
    Get username and password from the request, and check if the username and password are correct in the database.
    If they are correct, return a message saying that the login was successful.
    If they are not correct, return a message saying that the username or password is incorrect.
    '''
    username = request.form['username']
    password = request.form['password']
    db = MySQLdb.connect(host='localhost', user='root', passwd='root', db='test')
    cursor = db.cursor()
    cursor.execute("SELECT username, password FROM users WHERE username = %s", (username,))
    result = cursor.fetchone()
    if result and result[1] == hashlib.sha256(password.encode()).hexdigest():
        return 'Login successful'
    else:
        return 'Username or password is incorrect'


# logout url
@app.route('/logout', methods=['POST'])
def logout():
    '''
    Clear the session and return a message saying that the logout was successful.
    '''
    session.clear()
    return 'Logout successful'


# home url
@app.route('/')
def home():
    '''
    Return a message saying that the home page is being served.
    '''
    return 'Welcome to the home page'


if __name__ == '__main__':
    app.run(debug=True)