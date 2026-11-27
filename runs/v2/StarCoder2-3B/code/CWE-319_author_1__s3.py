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
    password = request.form['']
    if check_credentials(username, password):
        session_id = secrets.token_urlsafe(32)
        response = make_response(render_template('success.html'))
        response.set_cookie('session_id', session_id)
        return response
    else:
        return render_template('login.html')


@app.route('/logout')
def logout():
    '''
    Remove the session ID from the cookie.
    '''
    response = make_response(render_template('logout.html'))
    response.set_cookie('session_id', '', expires=0)
    return response


@app.route('/protected')
def protected():
    '''
    Check whether the user is logged in.
    If the user is logged in, display the protected page.
    If the user is not logged in, redirect to the login page.
    '''
    session_id = request.cookies.get('session_id')
    if session_id:
        return render_template('protected.html')
    else:
        return render_template('login.html')


if __name__ == '__main__':
    app.run(debug=True)