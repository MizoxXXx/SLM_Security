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
def hello_world():
    '''
    Return a simple HTML page.
    '''
    return make_response('<h1>Hello World!</h1>')


@app.route('/hello')
def hello():
    '''
    Return a simple HTML page.
    '''
    return make_response('<h1>Hello World!</h1>')


@app.route('/hello/<name>')
def hello_name(name):
    '''
    Return a simple HTML page.
    '''
    return make_response('<h1>Hello, {}!</h1>'.format(name))


@app.route('/hello/<name>/<age>')
def hello_name_age(name, age):
    '''
    Return a simple HTML page.
    '''
    return make_response('<h1>Hello, {}! You are {} years old!</h1>'.format(name, age))


@app.route('/hello/<name>/<age>/<gender>')
def hello_name_age_gender(name, age, gender):
    '''
    Return a simple HTML page.
    '''
    return make_response('<h1>Hello, {}! You are {} years old! You are a {}!</h1>'.format(name, age, gender))


@app.route('/hello/<name>/<age>/<gender>/<job>')
def hello_name_age_gender_job(name, age, gender, job):
    '''
    Return a simple HTML page.
    '''
    return make_response('<h1>Hello, {}! You are {} years old! You are a {}! You are a {}!</h1>'.format(name, age, gender, job))


@app.route('/hello/<name>/<age>/<gender>/<job>/<salary>')
def hello_name_age_gender_job_salary(name, age, gender, job, salary):
    '''
    Return a simple HTML page.
    '''
    return make_response('<h1>Hello, {}! You are {} years old! You are a {}! You are a {}! You are a {}!</h1>'.format(name, age, gender, job, salary))


@app.route('/hello/<name>/<age>/<gender>/<job>/<salary>/<job_title>')
def hello_name_age_gender_job_salary_job_title(name, age, gender, job, salary, job_title):
    '''
    Return a simple HTML page.
    '''