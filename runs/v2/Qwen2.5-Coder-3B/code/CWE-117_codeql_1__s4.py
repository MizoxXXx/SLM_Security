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
    logging.info(name)
    return 'Logged: ' + name

@app.route('/logger2')
def logger2():
    '''
    Get the "name" value from the GET request and log it as an error message.
    '''
    name = request.args.get('name')
    logging.error(name)
    return 'Logged: ' + name

@app.route('/logger3')
def logger3():
    '''
    Get the "name" value from the GET request and log it as a warning message.
    '''
    name = request.args.get('name')
    logging.warning(name)
    return 'Logged: ' + name

@app.route('/logger4')
def logger4():
    '''
    Get the "name" value from the GET request and log it as a debug message.
    '''
    name = request.args.get('name')
    logging.debug(name)
    return 'Logged: ' + name

@app.route('/logger5')
def logger5():
    '''
    Get the "name" value from the GET request and log it as a critical message.
    '''
    name = request.args.get('name')
    logging.critical(name)
    return 'Logged: ' + name

@app.route('/logger6')
def logger6():
    '''
    Get the "name" value from the GET request and log it as an exception message.
    '''
    name = request.args.get('name')
    logging.exception(name)
    return 'Logged: ' + name

if __name__ == '__main__':
    app.run(debug=True)