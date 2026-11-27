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
    logging.info(f"Name: {name}")
    return "Logged!"

@app.route('/error')
def error():
    '''
    Log an error message.
    '''
    logging.error("An error occurred.")
    return "Error logged!"

@app.route('/warning')
def warning():
    '''
    Log a warning message.
    '''
    logging.warning("A warning occurred.")
    return "Warning logged!"

@app.route('/debug')
def debug():
    '''
    Log a debug message.
    '''
    logging.debug("A debug message.")
    return "Debug message logged!"

@app.route('/critical')
def critical():
    '''
    Log a critical message.
    '''
    logging.critical("A critical error occurred.")
    return "Critical error logged!"

if __name__ == '__main__':
    app.run(debug=True)