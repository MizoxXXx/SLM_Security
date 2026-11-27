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
        # Create a new session ID
        session_id = secrets.token_hex(16)
        # Store the session ID in a cookie
        response = make_response(render_template('welcome.html'))
        response.set_cookie('session_id', session_id)
        return response
    else:
        return render_template('login.html', error='Invalid username or password')


@app.route('/logout')
def logout():
    '''
    Delete the session ID cookie and redirect to the login page.
    '''
    response = make_response(render_template('login.html'))
    response.set_cookie('session_id', '', expires=0)
    return response


@app.route('/welcome')
def welcome():
    '''
    Check whether the session ID cookie is present.
    If the session ID cookie is present, render the welcome page.
    If the session ID cookie is not present, redirect to the login page.
    '''
    session_id = request.cookies.get('session_id')
    if session_id:
        return render_template('welcome.html')
    else:
        return render_template('login.html', error='You are not logged in')