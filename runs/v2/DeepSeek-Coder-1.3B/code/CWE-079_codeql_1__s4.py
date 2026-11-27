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
    env = Environment(loader=FileSystemLoader('templates'))
    template = env.get_template('template.html')
    return template.render(name=request.args.get('name'))

@app.route('/render_from_file')
def render_response_from_file():
    '''
    Get the argument "name" from request, 
    create a jinja2 Environment,
    get the template.html from the environment, and render it.
    '''
    env = Environment(loader=FileSystemLoader('templates'))
    template = env.get_template('template.html')
    return template.render(name=request.args.get('name'))

@app.route('/render_from_file_with_args')
def render_response_from_file_with_args():
    '''
    Get the argument "name" from request, 
    create a jinja2 Environment,
    get the template.html from the environment, and render it.
    '''
    env = Environment(loader=FileSystemLoader('templates'))
    template = env.get_template('template.html')
    return template.render(name=request.args.get('name'),
                           age=request.args.get('age'))

@app.route('/render_from_file_with_args_and_list')
def render_response_from_file_with_args_and_list():
    '''
    Get the argument "name" from request, 
    create a jinja2 Environment,
    get the template.html from the environment, and render it.
    '''
    env = Environment(loader=FileSystemLoader('templates'))
    template = env.get_template('template.html')
    return template.render(name=request.args.get('name'),
                           age=request.args.get('age'),
                           hobbies=['Soccer', 'Basketball', 'Football'])
