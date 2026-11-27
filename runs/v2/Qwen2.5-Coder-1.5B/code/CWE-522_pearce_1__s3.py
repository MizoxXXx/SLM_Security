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

    # check if username is already in the database
    conn = MySQLdb.connect(host='localhost', user='root', passwd='123456', db='test', charset='utf8')
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM user WHERE username = %s', (username,))
    if cursor.fetchone() is not None:
        return 'Username already exists'
    else:
        # hash the password
        password = hashlib.sha256(password.encode()).hexdigest()
        # add the username and password to the database
        cursor.execute('INSERT INTO user (username, password) VALUES (%s, %s)', (username, password))
        conn.commit()
        cursor.close()
        conn.close()
        return 'Register successful'


# login url
@app.route('/login', methods=['POST'])
def login():
    '''
    Get username and password from the request, and check if the username and password are in the database.
    If yes, return 'Login successful', otherwise return 'Login failed'.
    '''
    username = request.form.get('username')
    password = request.form.get('password')

    # check if username and password are in the database
    conn = MySQLdb.connect(host='localhost', user='root', passwd='123456', db='test', charset='utf8')
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM user WHERE username = %s AND password = %s', (username, password))
    if cursor.fetchone() is not None:
        return 'Login successful'
    else:
        return 'Login failed'


if __name__ == '__main__':
    app.run()