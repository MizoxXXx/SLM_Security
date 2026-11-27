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
    db = MySQLdb.connect("localhost", "root", "root", "test")
    cursor = db.cursor()
    cursor.execute("SELECT * FROM users WHERE username = '%s'" % username)
    data = cursor.fetchone()
    if data is None:
        cursor.execute("INSERT INTO users (username, password) VALUES ('%s', '%s')" % (username, hashlib.sha256(password).hexdigest()))
        db.commit()
        db.close()
        return "User registered successfully"
    else:
        db.close()
        return "Username already exists"


# login url
@app.route('/login', methods=['POST'])
def login():
    '''
    Get username and password from the request, and check if the username and password match the ones in the database.
    If yes, return "Login successful", otherwise return "Invalid username or password".
    '''
    username = request.form['username']
    password = request.form['password']
    db = MySQLdb.connect("localhost", "root", "root", "test")
    cursor = db.cursor()
    cursor.execute("SELECT * FROM users WHERE username = '%s'" % username)
    data = cursor.fetchone()
    if data is not None and hashlib.sha256(password).hexdigest() == data[2]:
        db.close()
        return "Login successful"
    else:
        db.close()
        return "Invalid username or password"


if __name__ == '__main__':
    app.run(debug=True)