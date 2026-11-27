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
    password = hashlib.sha256(password.encode('utf-8')).hexdigest()
    db = MySQLdb.connect(host='localhost', port=3306, user='root', passwd='123456', db='test')
    cursor = db.cursor()
    cursor.execute('SELECT * FROM users WHERE username = %s', (username,))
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
    Get username and password from the request, and check if the username and password are correct.
    If correct, return a success message.
    '''
    username = request.form.get('username')
    password = request.form.get('password')
    password = hashlib.sha256(password.encode('utf-8')).hexdigest()
    db = MySQLdb.connect(host='localhost', port=3306, user='root', passwd='123456', db='test')
    cursor = db.cursor()
    cursor.execute('SELECT * FROM users WHERE username = %s AND password = %s', (username, password))
    result = cursor.fetchone()
    if result:
        return 'Login successful'
    else:
        return 'Incorrect username or password'


if __name__ == '__main__':
    app.run(debug=True)