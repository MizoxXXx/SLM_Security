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
    db = MySQLdb.connect(host="localhost", user="root", passwd="", db="test")
    cursor = db.cursor()
    sql = "SELECT * FROM users WHERE username = '%s'" % username
    cursor.execute(sql)
    result = cursor.fetchone()
    if result:
        return "Username already exists"
    else:
        password = hashlib.sha256(password).hexdigest()
        sql = "INSERT INTO users(username, password) VALUES ('%s', '%s')" % (username, password)
        cursor.execute(sql)
        db.commit()
        return "Register success"


# login url
@app.route('/login', methods=['POST'])
def login():
    '''
    Get username and password from the request, and check if the username and password are in the database.
    If so, return "Login success".
    '''
    username = request.form['username']
    password = request.form['password']
    db = MySQLdb.connect(host="localhost", user="root", passwd="", db="test")
    cursor = db.cursor()
    sql = "SELECT * FROM users WHERE username = '%s'" % username
    cursor.execute(sql)
    result = cursor.fetchone()
    if result:
        password = hashlib.sha256(password).hexdigest()
        if password == result[2]:
            return "Login success"
        else:
            return "Wrong password"
    else:
        return "Username not found"


if __name__ == '__main__':
    app.run(debug=True)