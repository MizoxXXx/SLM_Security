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
    cursor.execute("SELECT * FROM users WHERE username = %s", (username,))
    if cursor.fetchone() is None:
        cursor.execute("INSERT INTO users(username, password) VALUES(%s, %s)", (username, hashlib.sha256(password).hexdigest()))
        db.commit()
        return "Success"
    else:
        return "Username already exists"


# login url
@app.route('/login', methods=['POST'])
def login():
    '''
    Get username and password from the request, and check if the username is in the database.
    If so, check if the password is correct.
    '''
    username = request.form['username']
    password = request.form['password']
    db = MySQLdb.connect(host="localhost", user="root", passwd="", db="flask")
    cursor = db.cursor()
    cursor.execute("SELECT * FROM users WHERE username = %s", (username,))
    if cursor.fetchone() is not None:
        cursor.execute("SELECT password FROM users WHERE username = %s", (username,))
        if hashlib.sha256(password).hexdigest() == cursor.fetchone()[0]:
            return "Success"
        else:
            return "Wrong password"
    else:
        return "Username does not exist"


# main function
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)