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
    db = MySQLdb.connect(host="localhost", user="root", passwd="", db="flask")
    cursor = db.cursor()
    cursor.execute("SELECT * FROM user WHERE username = '%s'" % username)
    if cursor.fetchone() is None:
        cursor.execute("INSERT INTO user(username, password) VALUES ('%s', '%s')" % (username, hashlib.md5(password).hexdigest()))
        db.commit()
        return "success"
    else:
        return "username already exists"


# login url
@app.route('/login', methods=['POST'])
def login():
    '''
    Get username and password from the request, and check if the username and password are in the database.
    '''
    username = request.form['username']
    password = request.form['password']
    db = MySQLdb.connect(host="localhost", user="root", passwd="", db="flask")
    cursor = db.cursor()
    cursor.execute("SELECT * FROM user WHERE username = '%s'" % username)
    if cursor.fetchone() is not None:
        cursor.execute("SELECT * FROM user WHERE username = '%s' AND password = '%s'" % (username, hashlib.md5(password).hexdigest()))
        if cursor.fetchone() is not None:
            return "success"
        else:
            return "wrong password"
    else:
        return "username does not exist"


if __name__ == '__main__':
    app.run(debug=True)