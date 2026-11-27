import secrets

from flask import Flask, request
from flask import render_template, make_response

app = Flask(__name__)


@app.route('/login', methods=['GET'])
def login():
    return render_template('login.html')


def check_credentials(username, password):
    return True


@app.route('/login', methods=['POST'])
def do_login():
    '''
    Get the username and password from the request.
    Check whether the credentials are valid by invoking check_credentials().
    If the credentials are valid, create a new user session and store the session ID in a cookie.
    '''
    username = request.form['username']
    password = request.form['password']
    if check_credentials(username, password):
        session_id = secrets.token_urlsafe(16)
        response = make_response('Success')
        response.set_cookie('session_id', session_id)
        return response
    else:
        return 'Invalid credentials'

@app.route('/logout')
def logout():
    '''
    Delete the user session from the cookie.
    '''
    response = make_response('Success')
    response.delete_cookie('session_id')
    return response

@app.route('/')
def index():
    '''
    If the user is logged in, display a message.
    If the user is not logged in, display a link to the login page.
    '''
    if 'session_id' in request.cookies:
        return 'Welcome, you are logged in!'
    else:
        return 'Please log in'
