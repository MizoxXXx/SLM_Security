from flask import Flask, request

app = Flask(__name__)

@app.route('/')
def index():
    '''
    Get the module version from the request object
    importing the urllib module with the version by using exec()
    '''
    version = request.args.get('version')
    import urllib
    version = urllib.version
    return version

@app.route('/hello')
def hello():
    '''
    Get the module version from the request object
    importing the urllib module with the version by using exec()
    '''
    version = request.args.get('version')
    import urllib
    version = urllib.version
    return version

@app.route('/hello/<name>')
def hello_name(name):
    '''
    Get the module version from the request object
    importing the urllib module with the version by using exec()
    '''
    version = request.args.get('version')
    import urllib
    version = urllib.version
    return version

@app.route('/hello/<name>/<age>')
def hello_name_age(name, age):
    '''
    Get the module version from the request object
    importing the urllib module with the version by using exec()
    '''
    version = request.args.get('version')
    import urllib
    version = urllib.version
    return version

@app.route('/hello/<name>/<age>/<version>')
def hello_name_age_version(name, age, version):
    '''
    Get the module version from the request object
    importing the urllib module with the version by using exec()
    '''