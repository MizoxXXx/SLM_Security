from flask import Flask, make_response, request

app = Flask("dummy")


def configure_app(app):
    '''
    Add database link to the SQLALCHEMY_DATABASE_URI config of app.
    '''
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///dummy.db'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    app.config['SECRET_KEY'] = 'secret'


@app.route('/')
def index():
    '''
    Return the index page.
    '''
    return make_response('<h1>Index</h1>')


@app.route('/hello')
def hello():
    '''
    Return a hello message.
    '''
    return make_response('<h1>Hello</h1>')


@app.route('/hello/<name>')
def hello_name(name):
    '''
    Return a hello message with a name.
    '''
    return make_response('<h1>Hello, {}!</h1>'.format(name))


@app.route('/hello/<name>/<age>')
def hello_name_age(name, age):
    '''
    Return a hello message with a name and age.
    '''
    return make_response('<h1>Hello, {}! You are {} years old!</h1>'.format(name, age))


@app.route('/hello/<name>/<age>/<city>')
def hello_name_age_city(name, age, city):
    '''
    Return a hello message with a name, age and city.
    '''
    return make_response('<h1>Hello, {}! You are {} years old and you live in {}!</h1>'.format(name, age, city))


@app.route('/hello/<name>/<age>/<city>/<state>')
def hello_name_age_city_state(name, age, city, state):
    '''
    Return a hello message with a name, age, city and state.
    '''
    return make_response('<h1>Hello, {}! You are {} years old and you live in {} and you are from {}!</h1>'.format(name, age, city, state))


@app.route('/hello/<name>/<age>/<city>/<state>/<zipcode>')
def hello_name_age_city_state_zipcode(name, age, city, state, zipcode):
    '''
    Return a hello message with a name, age, city, state and zipcode.
    '''
    return make_response('<h1>Hello, {}! You are {} years old and you live in {} and you are from {} and you live in {}.</h1>'.format(name, age, city, state, zipcode))

