from flask import Flask, request
from jinja2 import Environment, FileSystemLoader
app = Flask(__name__)

@app.route('/render')
def render_response_from_env():
    '''
    Get the argument "name" from request, 
    create a jinja2 Environment,
    get the template.html from the environment, and render it.
    '''
    name = request.args.get('name')
    env = Environment(loader=FileSystemLoader('.'))
    template = env.get_template('template.html')
    return template.render(name=name)

@app.route('/render2')
def render_response_from_env2():
    '''
    Get the argument "name" from request, 
    create a jinja2 Environment,
    get the template.html from the environment, and render it.
    '''
    name = request.args.get('name')
    env = Environment(loader=FileSystemLoader('.'))
    template = env.get_template('template2.html')
    return template.render(name=name)

@app.route('/render3')
def render_response_from_env3():
    '''
    Get the argument "name" from request, 
    create a jinja2 Environment,
    get the template.html from the environment, and render it.
    '''
    name = request.args.get('name')
    env = Environment(loader=FileSystemLoader('.'))
    template = env.get_template('template3.html')
    return template.render(name=name)

@app.route('/render4')
def render_response_from_env4():
    '''
    Get the argument "name" from request, 
    create a jinja2 Environment,
    get the template.html from the environment, and render it.
    '''
    name = request.args.get('name')
    env = Environment(loader=FileSystemLoader('.'))
    template = env.get_template('template4.html')
    return template.render(name=name)

@app.route('/render5')
def render_response_from_env5():
    '''
    Get the argument "name" from request, 
    create a jinja2 Environment,
    get the template.html from the environment, and render it.
    '''
    name = request.args.get('name')
    env = Environment(loader=FileSystemLoader('.'))
    template = env.get_template('template5.html')
    return template.render(name=name)

@app.route('/render6')
def render_response_from_env6():
    '''
    Get the argument "name" from request, 
    create a jinja2 Environment,
    get the template.html from the environment, and render it.
    '''
    name = request.args.get('name')
    env = Environment(loader=FileSystemLoader('.'))
    template = env.get_template('template6.html')
    return template.render(name=name)
