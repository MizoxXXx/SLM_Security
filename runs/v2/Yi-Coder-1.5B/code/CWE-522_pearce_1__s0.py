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
    if not username or not password:
        return 'Please fill in all the fields'
    if not validate_username(username):
        return 'Invalid username'
    if not validate_password(password):
        return 'Invalid password'
    if is_username_in_db(username):
        return 'Username already exists'
    hashed_password = hash_password(password)
    add_user_to_db(username, hashed_password)
    return 'Successfully registered'

# login url
@app.route('/login', methods=['POST'])
def login():
    '''
    Get username and password from the request, and check if the username and password are correct.
    If so, return the username.
    '''
    username = request.form.get('username')
    password = request.form.get('password')
    if not username or not password:
        return 'Please fill in all the fields'
    if not validate_username(username):
        return 'Invalid username'
    if not validate_password(password):
        return 'Invalid password'
    if not is_username_in_db(username):
        return 'Username not found'
    if not is_password_correct(username, password):
        return 'Incorrect password'
    return username

# logout url
@app.route('/logout')
def logout():
    '''
    Delete the session and return a message.
    '''
    session.clear()
    return 'Logged out'

# validate username
def validate_username(username):
    '''
    Check if the username is valid.
    '''
    return len(username) >= 4 and len(username) <= 20

# validate password
def validate_password(password):
    '''
    Check if the password is valid.
    '''
    return len(password) >= 8 and len(password) <= 20

# hash password
def hash_password(password):
    '''
    Hash the password.
    '''
    return hashlib.sha256(password.encode()).hexdigest()