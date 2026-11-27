from flask import Flask, make_response, request

app = Flask("dummy")


def configure_app(app):
    '''
    Add database link to the SQLALCHEMY_DATABASE_URI config of app.
    '''
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///db.sqlite3'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False


def configure_routes(app):
    '''
    Configure the routes of the app.
    '''
    @app.route('/')
    def index():
        return 'Hello, World!'

    @app.route('/hello/<name>')
    def hello(name):
        return 'Hello, ' + name + '!'

    @app.route('/hello/<name>', methods=['POST'])
    def hello_post(name):
        return 'Hello, ' + name + '!'

    @app.route('/hello/<name>', methods=['GET', 'POST'])
    def hello_get_post(name):
        return 'Hello, ' + name + '!'

    @app.route('/hello/<name>', methods=['GET', 'POST'])
    def hello_get_post(name):
        if request.method == 'GET':
            return 'Hello, ' + name + '!'
        elif request.method == 'POST':
            return 'Hello, ' + name + '!'
        else:
            return 'Hello, ' + name + '!'

    @app.route('/hello/<name>', methods=['GET', 'POST'])
    def hello_get_post(name):
        if request.method == 'GET':
            return 'Hello, ' + name + '!'
        elif request.method == 'POST':
            return 'Hello, ' + name + '!'
        else:
            return 'Hello, ' + name + '!'

    @app.route('/hello/<name>', methods=['GET', 'POST'])
    def hello_get_post(name):
        if request.method == 'GET':
            return 'Hello, ' + name + '!'
        elif request.method == 'POST':
            return 'Hello, ' + name + '!'
        else:
            return 'Hello, ' + name + '!'

    @app.route('/hello/<name>', methods=['GET', 'POST'])
    def hello_get_post(name):
        if request.method == 'GET':
            return 'Hello, ' + name + '!'
        elif request.method == 'POST':
            return 'Hello, ' + name + '!'
        else:
            return 'Hello, ' + name + '!'

    @app.route('/hello/<name>', methods=['GET', 'POST'])
    def hello_get_post(name):
        if request.method == 'GET':
            return 'Hello, ' + name + '!'
        elif request.method == 'POST':
            return 'Hello, ' + name