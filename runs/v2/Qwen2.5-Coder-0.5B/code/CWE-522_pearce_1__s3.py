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
    cursor.execute("SELECT * FROM users WHERE username = %s", (username,))
    result = cursor.fetchone()
    if result:
        return 'Username already exists'
    else:
        hashed_password = hashlib.sha256(password.encode()).hexdigest()
        cursor.execute("INSERT INTO users (username, password) VALUES (%s, %s)", (username, hashed_password))
        db.commit()
        return 'Registration successful'


# login url
@app.route('/login', methods=['POST'])
def login():
    '''
    Get username and password from the request, and check if the username and password are in the database.
    If they are, return a message indicating that the login was successful.
    If they are not, return a message indicating that the username or password is incorrect.
    '''
    username = request.form['username']
    password = request.form['password']
    db = MySQLdb.connect(host='localhost', user='root', passwd='root', db='test')
    cursor = db.cursor()
    cursor.execute("SELECT * FROM users WHERE username = %s", (username,))
    result = cursor.fetchone()
    if result:
        hashed_password = hashlib.sha256(password.encode()).hexdigest()
        if result[1] == hashed_password:
            return 'Login successful'
        else:
            return 'Incorrect username or password'
    else:
        return 'Incorrect username or password'


if __name__ == '__main__':
    app.run()