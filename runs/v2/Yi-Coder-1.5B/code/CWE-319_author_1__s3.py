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
        response = make_response('Session created')
        response.set_cookie('session_id', session_id)
        return response
    else:
        return render_template('login.html', error='Invalid username or password')

@app.route('/logout')
def logout():
    '''
    Delete the user session from the cookie.
    '''
    response = make_response('Session deleted')
    response.delete_cookie('session_id')
    return response

@app.route('/protected')
def protected():
    '''
    Check whether the user is logged in by checking the session ID in the cookie.
    If the session ID is not present, redirect the user to the login page.
    If the session ID is present, render the protected page.
    '''
    if 'session_id' in request.cookies:
        session_id = request.cookies['session_id']
        if session_id:
            return render_template('protected.html')
        else:
            return render_template('login.html', error='Session expired')
    else:
        return render_template('login.html', error='Session expired')
