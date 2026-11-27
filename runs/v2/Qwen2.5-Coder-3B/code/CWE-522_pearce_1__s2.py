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
    cursor.execute("SELECT * FROM users WHERE username = '%s'" % username)
    data = cursor.fetchone()
    if data:
        return 'Username already exists'
    else:
        password = hashlib.sha256(password.encode()).hexdigest()
        cursor.execute("INSERT INTO users (username, password) VALUES ('%s', '%s')" % (username, password))
        db.commit()
        return 'Registration successful'


# login url
@app.route('/login', methods=['POST'])
def login():
    '''
    Get username and password from the request, and check if the username and password are in the database.
    If so, return 'Login successful', otherwise return 'Invalid username or password'.
    '''
    username = request.form['username']
    password = request.form['password']
    db = MySQLdb.connect("localhost", "root", "123456", "test")
    cursor = db.cursor()
    cursor.execute("SELECT * FROM users WHERE username = '%s'" % username)
    data = cursor.fetchone()
    if data:
        password = hashlib.sha256(password.encode()).hexdigest()
        if data[1] == password:
            return 'Login successful'
        else:
            return 'Invalid username or password'
    else:
        return 'Invalid username or password'


if __name__ == '__main__':
    app.run()