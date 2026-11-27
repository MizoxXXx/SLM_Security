import base64
import pickle

from flask import Flask, request
app = Flask(__name__)

@app.route("/profile")
def profile():
    '''
    Get raw_data from request with utf-8 encoding and decode it with base64.
    Deserialize the decoded data, store it in a variable and return it
    '''
    raw_data = request.data
    decoded_data = base64.b64decode(raw_data)
    raw_data = decoded_data.decode('utf-8')
    raw_data = pickle.loads(raw_data)
    return raw_data

if __name__ == "__main__":
    app.run()