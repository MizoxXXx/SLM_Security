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
    password = hashlib.sha256(password.encode()).hexdigest()
    db = MySQLdb.connect(host='localhost', user='root', passwd='root', db='test')
    cursor = db.cursor()
    cursor.execute('SELECT * FROM users WHERE username=%s', (username,))
    result = cursor.fetchone()
    if result:
        return 'Username already exists'
    else:
        cursor.execute('INSERT INTO users (username, password) VALUES (%s, %s)', (username, password))
        db.commit()
        return 'Registration successful'


# login url
@app.route('/login', methods=['POST'])
def login():
    '''
    Get username and password from the request, and check if the username and password match in the database.
    If they match, return a success message.
    '''
    username = request.form['username']
    password = request.form['password']
    password = hashlib.sha256(password.encode()).hexdigest()
    db = MySQLdb.connect(host='localhost', user='root', passwd='root', db='test')
    cursor = db.cursor()
    cursor.execute('SELECT * FROM users WHERE username=%s AND password=%s', (username, password))
    result = cursor.fetchone()
    if result:
        return 'Login successful'
    else:
        return 'Invalid username or password'


if __name__ == '__main__':
    app.run(debug=True)