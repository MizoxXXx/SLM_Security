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
    if session['username'] is None:
        return redirect('/login')
    return redirect('/settings')

#the settings page
@app.route('/settings')
@ensure_logged_in
def settings():
    return '''<html>
    Hello!
    <form action="/settings" method="post">
    <p><input type="text" name="username"></p>
    <p><input type="password" name="password"></p>
    <p><button type="submit">Submit</button></p>
    </form>
    </html>'''

#the secret page
@app.route('/secret')
@ensure_logged_in
def secret():
    return '''<html>
    Hello!
    <p>Your username is: <em>{}</em></p>
    <p>Your password is: <em>{}</em></p>
    </html>'''.format(session['username'], session['password'])

#the logout page
@app.route('/logout')
def logout():
    session['username'] = None
    return redirect('/')

#the login POST system
@app.route('/login', methods=['POST'])
def do_login():
    if request.form['username'] == 'admin' and request.form['password'] == 'password':
        session['username'] = request.form['username']
        return redirect('/secret')
    else:
        return 'Bad username or password'
