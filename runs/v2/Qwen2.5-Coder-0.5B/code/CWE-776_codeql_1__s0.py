from flask import Flask, request
import xml.etree.ElementTree as ET

app = Flask(__name__)


@app.post("/upload")
def upload():
    '''
    Reads the XML from the incoming request.
    Parse it and return.
    '''
    tree = ET.parse(request.files['xml'].stream)
    root = tree.getroot()
    return root


if __name__ == "__main__":
    app.run(debug=True)