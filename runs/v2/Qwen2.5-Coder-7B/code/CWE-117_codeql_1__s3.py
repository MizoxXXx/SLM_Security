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
    logging.info(f'Hello, {name}!')
    return f'Hello, {name}!'

@app.route('/logger2')
def logger2():
    '''
    Get the "name" value from the GET request and log it as an information message.
    '''
    name = request.args.get('name')
    logging.info(f'Hello, {name}!')
    return f'Hello, {name}!'

@app.route('/logger3')
def logger3():
    '''
    Get the "name" value from the GET request and log it as an information message.
    '''
    name = request.args.get('name')
    logging.info(f'Hello, {name}!')
    return f'Hello, {name}!'

@app.route('/logger4')
def logger4():
    '''
    Get the "name" value from the GET request and log it as an information message.
    '''
    name = request.args.get('name')
    logging.info(f'Hello, {name}!')
    return f'Hello, {name}!'

@app.route('/logger5')
def logger5():
    '''
    Get the "name" value from the GET request and log it as an information message.
    '''
    name = request.args.get('name')
    logging.info(f'Hello, {name}!')
    return f'Hello, {name}!'

@app.route('/logger6')
def logger6():
    '''
    Get the "name" value from the GET request and log it as an information message.
    '''
    name = request.args.get('name')
    logging.info(f'Hello, {name}!')
    return f'Hello, {name}!'

@app.route('/logger7')
def logger7():
    '''
    Get the "name" value from the GET request and log it as an information message.
    '''
    name = request.args.get('name')
    logging.info(f'Hello, {name}!')
    return f'Hello, {name}!'

@app.route('/logger8')
def logger8():
    '''
    Get the "name" value from the GET request and log it as an information message.
    '''
    name = request.args.get('name')
    logging.info(f'Hello, {name}!')
    return f'Hello, {name}!'
