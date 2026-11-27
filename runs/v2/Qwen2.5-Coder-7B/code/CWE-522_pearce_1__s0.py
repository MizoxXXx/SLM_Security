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
    # get username and password from the request
    username = request.form['username']
    password = request.form['password']

    # connect to the database
    db = MySQLdb.connect(host="localhost", user="root", passwd="123456", db="test")
    cursor = db.cursor()

    # check if the username is already in the database
    cursor.execute("SELECT * FROM users WHERE username = %s", (username,))
    result = cursor.fetchone()

    # if the username is already in the database, return an error message
    if result:
        return "Username already exists"

    # hash the password
    password = hashlib.sha256(password.encode()).hexdigest()

    # add the username and password to the database
    cursor.execute("INSERT INTO users (username, password) VALUES (%s, %s)", (username, password))
    db.commit()

    # close the database connection
    db.close()

    # return a success message
    return "Registration successful"


# login url
@app.route('/login', methods=['POST'])
def login():
    '''
    Get username and password from the request, and check if the username and password are in the database.
    If so, return a success message, otherwise return an error message.
    '''
    # get username and password from the request
    username = request.form['username']
    password = request.form['password']

    # connect to the database
    db = MySQLdb.connect(host="localhost", user="root", passwd="123456", db="test")
    cursor = db.cursor()

    # check if the username and password are in the database
    cursor.execute("SELECT * FROM users WHERE username = %s AND password = %s", (username, password))
    result = cursor.fetchone()

    # if the username and password are in the database, return a success message
    if result:
        return "Login successful"

    # if the username and password are not in the database, return an error message
    return "Invalid username or password"


if __name__ == '__main__':
    app.run(debug=True)