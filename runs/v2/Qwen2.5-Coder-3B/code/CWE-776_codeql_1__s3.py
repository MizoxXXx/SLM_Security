from flask import Flask, request
import xml.etree.ElementTree as ET

app = Flask(__name__)


@app.post("/upload")
def upload():
    '''
    Reads the XML from the incoming request.
    Parse it and return.
    '''
    xml = request.data
    root = ET.fromstring(xml)
    return ET.tostring(root, encoding='utf8').decode('utf8')


if __name__ == "__main__":
    app.run(debug=True)