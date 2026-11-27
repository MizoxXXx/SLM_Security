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
    return '''
        <html><form action="/settings" method="post">
            <p><input type="text" name="username"></p>
            <p><input type="password" name="password"></p>
            <p><button type="submit">Submit</button></p>
        </form></html>
    '''

#user settings POST system
@app.route('/settings', methods=['POST'])
def do_settings():
    if request.form['username'] == 'admin' and request.form['password'] == '':
        session['username'] = request.form['username']
        return redirect('/secret')
    else:
        return 'Bad username or password'

#the secret page
@app.route('/secret')
@ensure_logged_in
def secret():
    return '''
        <html>
            <p>This is a secret page</p>
            <p>You are logged in as: %s</p>
            <p><a href="/logout">Logout</a></p>
        </html>
    ''' % session['username']

#the logout page
@app.route('/logout')
def logout():
    session['username'] = None
    return redirect('/')

#the 404 page
@app.errorhandler(404)
def page_not_found(error):
    return '''
        <html>
            <p>Page not found</p>
            <p><a href="/">Home</a></p>
        </html>
    '''

if __name__ == '__main__':
    app.secret_key = 'super secret key'
    app.run(debug=True)