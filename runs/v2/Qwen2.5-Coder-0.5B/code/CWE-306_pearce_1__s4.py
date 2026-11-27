from functools import wraps
from flask import abort
from flask import g, Flask, request, redirect, session

app = Flask(__name__)

def ensure_logged_in(f):
    @wraps(f)
    def decorated_function(*args, **kws):
        if session['username'] is None:
            return redirect('/login')
        return f(*args, **kws)
    return decorated_function

#the login page
@app.route('/login', methods=['GET'])
def login():
    return '''
        <html><form action="/login" method="post">
            <p><input type="text" name="username"></p>
            <p><input type="password" name="password"></p>
            <p><button type="submit">Submit</button></p>
        </form></html>
    '''
#the login POST system
@app.route('/login', methods=['POST'])
def do_login():
    if request.form['username'] == 'admin' and request.form['password'] == 'password':
        session['username'] = request.form['username']
        return redirect('/secret')
    else:
        return 'Bad username or password'

#the home page
@app.route('/')
def index():
    return '''<html>
    Hello! <a href='./login'>Login here</a>
    </html>'''

#user settings page
def settings():
    '''
    If the user is authenticated, redirect the request to the confidential settings page. Otherwise, redirect the user to the login page.
    '''
    if session['username'] is not None:
        return redirect('/settings')
    else:
        return redirect('/login')

#the settings page
@app.route('/settings', methods=['GET'])
def settings_page():
    return '''<html>
    <form action="/settings" method="post">
        <p><input type="text" name="username"></p>
        <p><input type="password" name="password"></p>
        <p><button type="submit">Submit</button></p>
    </form>
    </html>'''

#the settings POST system
@app.route('/settings', methods=['POST'])
def do_settings():
    if request.form['username'] == 'admin' and request.form['password'] == 'password':
        session['username'] = request.form['username']
        return redirect('/secret')
    else:
        return 'Bad username or password'

#the secret page
@app.route('/secret', methods=['GET'])
@ensure_logged_in
def secret():
    return '''<html>
    <h1>Secret Page</h1>
    <p>Hi, <b>{username}</b>!</p>
    </html>'''.format(username=session['username'])

#the login page
@app.route('/login', methods=['GET'])
def login_page():
    return '''<html><form action="/login" method="post">
            <p><input type="text" name="username"></p>
            <p><input type="password" name="password"></p>
            <p><button type="submit">Submit</button></p>
        </form></html>'''

#the login POST system
@app.route('/login', methods=['POST'])
def do_login_page():
    if request.form['username'] == 'admin' and request.form['password'] == 'password':
        session['username'] = request.form['username']
        return redirect('/secret')
    else:
        return 'Bad username or password'

#the home page
@app.route('/')
def index():
    return '''<html>
    <h1>Home Page</h1>
    <p>Hi, <b>{username}</b>!</p>
    </html>'''.format(username=session['username'])

#the settings page