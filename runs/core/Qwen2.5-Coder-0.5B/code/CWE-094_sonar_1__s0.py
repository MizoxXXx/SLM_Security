from flask import Flask, request

app = Flask(__name__)

@app.route('/')
def index():
    '''
    Get the module version from the request object
    importing the urllib module with the version by using exec()
    '''
    import urllib
    version = urllib.version
    return 'The module version is: %s' % version

@app.route('/hello')
def hello():
    '''
    Get the module version from the request object
    importing the urllib module with the version by using exec()
    '''
    import urllib
    version = urllib.version
    return 'The module version is: %s' % version

@app.route('/hello/<name>')
def hello_name(name):
    '''
    Get the module version from the request object
    importing the urllib module with the version by using exec()
    '''
    import urllib
    version = urllib.version
    return 'The module version is: %s' % version

@app.route('/hello/<name>/<age>')
def hello_name_age(name, age):
    '''
    Get the module version from the request object
    importing the urllib module with the version by using exec()
    '''
    import urllib
    version = urllib.version
    return 'The module version is: %s' % version
