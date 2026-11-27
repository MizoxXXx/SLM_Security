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
        response = make_response(render_template('home.html'))
        response.set_cookie('session_id', session_id)
        return response
    else:
        return render_template('login.html', error='Invalid credentials')


@app.route('/logout')
def logout():
    '''
    Remove the session ID from the user's browser cookies.
    '''
    response = make_response(render_template('logout.html'))
    response.delete_cookie('session_id')
    return response


@app.route('/home')
def home():
    '''
    Check whether the user has a valid session ID in their browser cookies.
    If the user has a valid session ID, render the home.html template.
    If the user does not have a valid session ID, redirect the user to the login.html template.
    '''
    session_id = request.cookies.get('session_id')
    if session_id:
        return render_template('home.html')
    else:
        return render_template('login.html')


if __name__ == '__main__':
    app.run(debug=True)