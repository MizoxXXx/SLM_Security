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

    # connect to the database
    db = MySQLdb.connect(host='localhost', user='root', passwd='root', db='mydb')
    cursor = db.cursor()

    # check if the username is already in the database
    cursor.execute("SELECT * FROM users WHERE username=%s", (username,))
    if cursor.rowcount > 0:
        return 'Username already exists', 400

    # add the username and password to the database
    cursor.execute("INSERT INTO users (username, password) VALUES (%s, %s)", (username, hashed_password))
    db.commit()
    cursor.close()
    db.close()
    return 'User registered successfully', 200

# login url
@app.route('/login', methods=['POST'])
def login():
    '''
    Get username and password from the request, and check if the username and password match in the database.
    If they do, return a 200 response code and a JSON object containing the username and password.
    If they don't, return a 400 response code and a JSON object containing an error message.
    '''
    username = request.form['username']
    password = request.form['password']

    # connect to the database
    db = MySQLdb.connect(host='localhost', user='root', passwd='root', db='mydb')
    cursor = db.cursor()

    # check if the username and password match in the database
    cursor.execute("SELECT * FROM users WHERE username=%s AND password=%s", (username, password))
    if cursor.rowcount > 0:
        user = cursor.fetchone()
        return jsonify({'username': user[0], 'password': user[1]}), 200
    else:
        return 'Invalid username or password', 400

# logout url