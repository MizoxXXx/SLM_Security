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
    conn = MySQLdb.connect(host='localhost', user='root', passwd='', db='test')
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM user WHERE username = '%s'" % username)
    if cursor.fetchone():
        return 'Username already exists'
    else:
        cursor.execute("INSERT INTO user (username, password) VALUES ('%s', '%s')" % (username, hashlib.sha1(password).hexdigest()))
        conn.commit()
        return 'Register success'


# login url
@app.route('/login', methods=['POST'])
def login():
    '''
    Get username and password from the request, and check if the username and password are in the database.
    '''
    username = request.form['username']
    password = request.form['password']
    conn = MySQLdb.connect(host='localhost', user='root', passwd='', db='test')
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM user WHERE username = '%s'" % username)
    if cursor.fetchone():
        cursor.execute("SELECT * FROM user WHERE username = '%s' AND password = '%s'" % (username, hashlib.sha1(password).hexdigest()))
        if cursor.fetchone():
            return 'Login success'
        else:
            return 'Wrong password'
    else:
        return 'Username not found'


if __name__ == '__main__':
    app.run(debug=True)