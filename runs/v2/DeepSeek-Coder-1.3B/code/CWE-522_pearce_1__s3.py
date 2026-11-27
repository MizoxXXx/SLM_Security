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

    # check if the username is already in the database
    db = MySQLdb.connect(host='localhost', user='root', passwd='root', db='test')
    cursor = db.cursor()
    cursor.execute('SELECT * FROM users WHERE username=%s', (username,))
    result = cursor.fetchone()
    if result:
        return 'Username already exists'

    # add the username and password to the database
    password = hashlib.sha256(password.encode()).hexdigest()
    cursor.execute('INSERT INTO users (username, password) VALUES (%s, %s)', (username, password))
    db.commit()
    return 'Registration successful'


# login url
@app.route('/login', methods=['POST'])
def login():
    '''
    Get username and password from the request, and check if the username and password are correct.
    If correct, return a success message.
    '''
    username = request.form['username']
    password = request.form['password']

    # check if the username and password are correct
    db = MySQLdb.connect(host='localhost', user='root', passwd='root', db='test')
    cursor = db.cursor()
    cursor.execute('SELECT * FROM users WHERE username=%s', (username,))
    result = cursor.fetchone()
    if result:
        password_hash = result[2]
        if hashlib.sha256(password.encode()).hexdigest() == password_hash:
            return 'Login successful'
        else:
            return 'Incorrect password'
    else:
        return 'Username not found'


if __name__ == '__main__':
    app.run(debug=True)