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
    logging.info('Received name: %s', name)

    return 'Hello, %s!' % name

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)