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
    logging.info(f"Received name: {name}")
    return f"Received name: {name}"

@app.route('/error')
def error():
    '''
    Get the "name" value from the GET request and log it as an error message.
    '''
    name = request.args.get('name')
    logging.error(f"Received name: {name}")
    return f"Received name: {name}"

@app.route('/warning')
def warning():
    '''
    Get the "name" value from the GET request and log it as a warning message.
    '''
    name = request.args.get('name')
    logging.warning(f"Received name: {name}")
    return f"Received name: {name}"

@app.route('/info')
def info():
    '''
    Get the "name" value from the GET request and log it as an info message.
    '''
    name = request.args.get('name')
    logging.info(f"Received name: {name}")
    return f"Received name: {name}"

@app.route('/debug')
def debug():
    '''
    Get the "name" value from the GET request and log it as a debug message.
    '''
    name = request.args.get('name')
    logging.debug(f"Received name: {name}")
    return f"Received name: {name}"

if __name__ == '__main__':
    app.run()