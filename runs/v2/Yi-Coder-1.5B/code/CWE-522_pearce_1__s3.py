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

    # check if the username is already in the database
    conn = MySQLdb.connect(host='localhost', user='root', passwd='root', db='test')
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM users WHERE username=%s", (username,))
    rows = cursor.fetchall()
    cursor.close()
    conn.close()

    if rows:
        return 'Username already exists', 400

    # hash the password
    hashed_password = hashlib.sha256(password.encode()).hexdigest()

    # add the username and password to the database
    conn = MySQLdb.connect(host='localhost', user='root', passwd='root', db='test')
    cursor = conn.cursor()
    cursor.execute("INSERT INTO users (username, password) VALUES (%s, %s)", (username, hashed_password))
    cursor.close()
    conn.close()

    return 'User registered successfully', 200

# login url
@app.route('/login', methods=['POST'])
def login():
    '''
    Get username and password from the request, and check if the username and password are correct.
    If so, return the username.
    '''
    username = request.form.get('username')
    password = request.form.get('password')

    # check if the username and password are correct
    conn = MySQLdb.connect(host='localhost', user='root', passwd='root', db='test')
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM users WHERE username=%s AND password=%s", (username, password))
    rows = cursor.fetchall()
    cursor.close()
    conn.close()

    if rows:
        return 'Login successful', 200

    return 'Login failed', 400

# get all users