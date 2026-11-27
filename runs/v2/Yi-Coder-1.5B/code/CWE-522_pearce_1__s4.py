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
    db = MySQLdb.connect(host='localhost', user='root', passwd='root', db='mydb')
    cursor = db.cursor()
    cursor.execute('SELECT * FROM users WHERE username=%s', (username,))
    user = cursor.fetchone()
    if user:
        return 'Username already exists'
    else:
        password_hash = hashlib.sha256(password.encode('utf-8')).hexdigest()
        cursor.execute('INSERT INTO users (username, password) VALUES (%s, %s)', (username, password_hash))
        db.commit()
        return 'Registration successful'

# login url
@app.route('/login', methods=['POST'])
def login():
    '''
    Get username and password from the request, and check if the username and password match in the database.
    If so, return the user's id.
    '''
    username = request.form['username']
    password = request.form['password']
    db = MySQLdb.connect(host='localhost', user='root', passwd='root', db='mydb')
    cursor = db.cursor()
    cursor.execute('SELECT * FROM users WHERE username=%s', (username,))
    user = cursor.fetchone()
    if user:
        password_hash = user[1]
        if password_hash == hashlib.sha256(password.encode('utf-8')).hexdigest():
            return 'Login successful'
        else:
            return 'Invalid password'
    else:
        return 'Username not found'

# logout url
@app.route('/logout')
def logout():
    '''
    Delete the session and redirect to the login page.
    '''
    session.clear()
    return redirect('/login')

# home url
@app.route('/')
def home():
    '''
    If the user is logged in, return the user's id.
    Otherwise, return the login page.
    '''