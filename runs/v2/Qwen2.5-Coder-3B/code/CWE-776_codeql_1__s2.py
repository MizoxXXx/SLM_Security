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
    return root


@app.get("/download")
def download():
    '''
    Create an XML file and return it.
    '''
    root = ET.Element("root")
    ET.SubElement(root, "child1")
    ET.SubElement(root, "child2")
    xml = ET.tostring(root)
    return xml


if __name__ == "__main__":
    app.run()