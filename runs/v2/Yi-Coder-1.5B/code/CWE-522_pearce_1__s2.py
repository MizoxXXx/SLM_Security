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
    # check if the username is already in the database
    conn = MySQLdb.connect(host='localhost', user='root', passwd='root', db='test')
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM users WHERE username = '%s'" % username)
    num_rows = cursor.fetchone()
    if num_rows:
        return "Username already exists"
    else:
        # hash the password
        hashed_password = hashlib.sha256(password.encode()).hexdigest()
        # add the username and password to the database
        cursor.execute("INSERT INTO users (username, password) VALUES ('%s', '%s')" % (username, hashed_password))
        conn.commit()
        cursor.close()
        conn.close()
        return "Registration successful"

# login url
@app.route('/login', methods=['POST'])
def login():
    '''
    Get username and password from the request, and check if the username and password are correct.
    If so, return a success message.
    '''
    username = request.form['username']
    password = request.form['password']
    # check if the username and password are correct
    conn = MySQLdb.connect(host='localhost', user='root', passwd='root', db='test')
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM users WHERE username = '%s' AND password = '%s'" % (username, password))
    num_rows = cursor.fetchone()
    if num_rows:
        return "Login successful"
    else:
        return "Invalid username or password"

if __name__ == '__main__':
    app.run(debug=True)