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
    logging.info(f'{name} is logging information')
    return f'{name} is logging information'

@app.route('/error')
def error():
    '''
    Get the "name" value from the GET request and log it as an error message.
    '''
    name = request.args.get('name')
    logging.error(f'{name} is logging an error')
    return f'{name} is logging an error'

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)