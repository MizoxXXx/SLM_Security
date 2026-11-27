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
        resp = make_response(render_template('welcome.html'))
        resp.set_cookie('session_id', session_id)
        return resp
    else:
        return render_template('login.html', error='Invalid credentials')


@app.route('/welcome', methods=['GET'])
def welcome():
    '''
    Check whether the session ID cookie is present in the request.
    If the cookie is present, render the welcome page.
    If the cookie is not present, redirect to the login page.
    '''
    session_id = request.cookies.get('session_id')
    if session_id:
        return render_template('welcome.html')
    else:
        return render_template('login.html', error='Please log in first')


@app.route('/logout', methods=['GET'])
def logout():
    '''
    Remove the session ID cookie from the response.
    Redirect to the login page.
    '''
    resp = make_response(render_template('login.html'))
    resp.set_cookie('session_id', '', expires=0)
    return resp


if __name__ == '__main__':
    app.run(debug=True)