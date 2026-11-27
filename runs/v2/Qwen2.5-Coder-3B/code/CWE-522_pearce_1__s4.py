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
    db = MySQLdb.connect(host="localhost", user="root", passwd="password", db="test")
    cursor = db.cursor()
    cursor.execute("SELECT * FROM users WHERE username = '%s'" % username)
    if cursor.rowcount == 0:
        cursor.execute("INSERT INTO users (username, password) VALUES ('%s', '%s')" % (username, hashlib.sha256(password).hexdigest()))
        db.commit()
        return "User registered successfully"
    else:
        return "Username already exists"


# login url
@app.route('/login', methods=['POST'])
def login():
    '''
    Get username and password from the request, and check if the username and password match the ones in the database.
    If they do, return a success message. If not, return an error message.
    '''
    username = request.form['username']
    password = request.form['password']
    db = MySQLdb.connect(host="localhost", user="root", passwd="password", db="test")
    cursor = db.cursor()
    cursor.execute("SELECT * FROM users WHERE username = '%s'" % username)
    if cursor.rowcount == 0:
        return "Username does not exist"
    else:
        cursor.execute("SELECT * FROM users WHERE username = '%s' AND password = '%s'" % (username, hashlib.sha256(password).hexdigest()))
        if cursor.rowcount == 0:
            return "Incorrect password"
        else:
            return "Login successful"


if __name__ == '__main__':
    app.run(debug=True)