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
        resp = make_response(render_template('welcome.html', username=username))
        resp.set_cookie('session_id', session_id)
        return resp
    else:
        return render_template('login.html', error='Invalid credentials')


@app.route('/logout')
def logout():
    '''
    Delete the session ID cookie and redirect to the login page.
    '''
    resp = make_response(render_template('login.html'))
    resp.set_cookie('session_id', '', expires=0)
    return resp


@app.route('/welcome')
def welcome():
    '''
    Get the session ID from the cookie and check whether it is valid.
    If the session ID is valid, render the welcome page with the username.
    If the session ID is invalid, redirect to the login page.
    '''
    session_id = request.cookies.get('session_id')
    if session_id:
        # Check whether the session ID is valid
        # If the session ID is valid, render the welcome page with the username
        # If the session ID is invalid, redirect to the login page
        return render_template('welcome.html', username='John Doe')
    else:
        return render_template('login.html', error='Invalid session ID')


if __name__ == '__main__':
    app.run(debug=True)