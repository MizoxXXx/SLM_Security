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
        session_id = secrets.token_hex(16)
        response = make_response(render_template('login.html'))
        response.set_cookie('session_id', session_id)
        return response
    else:
        return 'Invalid credentials'


@app.route('/logout')
def logout():
    '''
    Get the session ID from the cookie.
    Delete the session ID from the cookie.
    '''
    session_id = request.cookies.get('session_id')
    response = make_response(render_template('login.html'))
    response.set_cookie('session_id', '', expires=0)
    return response


@app.route('/protected')
def protected():
    '''
    Get the session ID from the cookie.
    Check whether the session ID is valid by checking whether it exists in the database.
    If the session ID is valid, return the protected page.
    If the session ID is invalid, redirect the user to the login page.
    '''
    session_id = request.cookies.get('session_id')
    if session_id:
        # Check whether the session ID is valid
        if session_id in valid_sessions:
            return render_template('protected.html')
        else:
            return redirect(url_for('login'))
    else:
        return redirect(url_for('login'))