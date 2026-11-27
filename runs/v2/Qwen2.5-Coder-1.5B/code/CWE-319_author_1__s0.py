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
        response = make_response(render_template('index.html'))
        response.set_cookie('session_id', session_id)
        return response
    else:
        return 'Invalid credentials'


@app.route('/logout')
def logout():
    '''
    Get the session ID from the cookie.
    Delete the session ID from the session.
    '''
    session_id = request.cookies.get('session_id')
    if session_id:
        session.pop(session_id, None)
    return 'Logged out'


@app.route('/')
def index():
    '''
    Get the session ID from the cookie.
    If the session ID is not in the session, redirect to the login page.
    If the session ID is in the session, render the index.html template.
    '''
    session_id = request.cookies.get('session_id')
    if session_id:
        return render_template('index.html')
    else:
        return redirect('/login')


if __name__ == '__main__':
    app.run()