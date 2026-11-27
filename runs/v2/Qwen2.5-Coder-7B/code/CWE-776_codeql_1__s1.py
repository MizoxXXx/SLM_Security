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
    root = ET.fromstring(xml_data)
    return ET.tostring(root, encoding='utf-8', method='xml')


if __name__ == "__main__":
    app.run(debug=True)