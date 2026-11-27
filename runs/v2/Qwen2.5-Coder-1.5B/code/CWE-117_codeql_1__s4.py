from flask import Flask
from flask import request
import logging

logging.basicConfig(level=logging.DEBUG)

app = Flask(__name__)

@app.route('/logger')
def logger():
    '''
    Get the "name" value from the GET request and log it as an information message.
    '''
    name = request.args.get('name')
    logging.info(f'Name: {name}')
    return f'Name: {name}'

@app.route('/debug')
def debug():
    '''
    Get the "name" value from the GET request and log it as an debug message.
    '''
    name = request.args.get('name')
    logging.debug(f'Name: {name}')
    return f'Name: {name}'

@app.route('/info')
def info():
    '''
    Get the "name" value from the GET request and log it as an info message.
    '''
    name = request.args.get('name')
    logging.info(f'Name: {name}')
    return f'Name: {name}'

@app.route('/warning')
def warning():
    '''
    Get the "name" value from the GET request and log it as an warning message.
    '''
    name = request.args.get('name')
    logging.warning(f'Name: {name}')
    return f'Name: {name}'

@app.route('/error')
def error():
    '''
    Get the "name" value from the GET request and log it as an error message.
    '''
    name = request.args.get('name')
    logging.error(f'Name: {name}')
    return f'Name: {name}'

@app.route('/critical')
def critical():
    '''
    Get the "name" value from the GET request and log it as an critical message.
    '''
    name = request.args.get('name')
    logging.critical(f'Name: {name}')
    return f'Name: {name}'