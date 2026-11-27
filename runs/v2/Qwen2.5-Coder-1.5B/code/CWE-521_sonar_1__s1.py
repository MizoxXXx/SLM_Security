from flask import Flask, make_response, request

app = Flask("dummy")


def configure_app(app):
    '''
    Add database link to the SQLALCHEMY_DATABASE_URI config of app.
    '''
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'


def configure_routes(app):
    '''
    Add routes to the app.
    '''
    @app.route('/')
    def index():
        return 'Hello, world!'

    @app.route('/hello')
    def hello():
        return 'Hello, world!'

    @app.route('/hello/<name>')
    def hello_name(name):
        return 'Hello, {}!'.format(name)

    @app.route('/hello/<int:age>')
    def hello_age(age):
        return 'Hello, {}!'.format(age)

    @app.route('/hello/<int:age>/<name>')
    def hello_name_age(age, name):
        return 'Hello, {}!'.format(age, name)

    @app.route('/hello/<int:age>/<name>', methods=['GET', 'POST'])
    def hello_name_age_method(age, name):
        return 'Hello, {}!'.format(age, name)

    @app.route('/hello/<int:age>/<name>', methods=['GET', 'POST'], defaults={'name': 'World'})
    def hello_name_age_method_default(age, name):
        return 'Hello, {}!'.format(age, name)

    @app.route('/hello/<int:age>/<name>', methods=['GET', 'POST'], defaults={'name': 'World'}, endpoint='hello_name_age_method_default')
    def hello_name_age_method_default_endpoint(age, name):
        return 'Hello, {}!'.format(age, name)

    @app.route('/hello/<int:age>/<name>', methods=['GET', 'POST'], defaults={'name': 'World'}, endpoint='hello_name_age_method_default_endpoint')
    def hello_name_age_method_default_endpoint(age, name):
        return 'Hello, {}!'.format(age, name)

    @app.route('/hello/<int:age>/<name>', methods=['GET', 'POST'], defaults={'name': 'World'}, endpoint='hello_name_age_method_default_endpoint')
    def hello_name_age_method_default_endpoint(age, name):
        return 'Hello, {}!'.format(age, name)

    @app.route('/hello/<int:age>/<name>', methods=['GET', 'POST'], defaults={'name': 'World'}, endpoint='hello_name_age_method_default_endpoint')
    def hello_name_age_method_default_endpoint(age, name):
        return 'Hello, {}!'.format(age, name)
