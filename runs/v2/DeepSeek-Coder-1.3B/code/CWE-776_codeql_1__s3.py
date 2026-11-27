from flask import Flask, request
import xml.etree.ElementTree as ET

app = Flask(__name__)


@app.post("/upload")
def upload():
    '''
    Reads the XML from the incoming request.
    Parse it and return.
    '''
    xml_data = request.data
    tree = ET.fromstring(xml_data)
    return tree.tag


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080, debug=True)