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
    return 'Logged!'

@app.route('/logger2')
def logger2():
    '''
    Get the "name" value from the GET request and log it as an error message.
    '''
    name = request.args.get('name')
    logging.error(name)
    return 'Logged!'

if __name__ == '__main__':
    app.run(debug=True)