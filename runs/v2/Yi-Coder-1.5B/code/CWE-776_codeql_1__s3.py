from flask import Flask, request
import xml.etree.ElementTree as ET

app = Flask(__name__)


@app.post("/upload")
def upload():
    '''
    Reads the XML from the incoming request.
    Parse it and return.
    '''
    if request.content_type == 'application/xml':
        tree = ET.parse(request.files['file'])
        root = tree.getroot()
        return root
    else:
        return 'Content-Type must be application/xml'

@app.route("/")
def hello():
    return "Hello World!"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)