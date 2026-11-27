from flask import Flask, request
import xml.etree.ElementTree as ET

app = Flask(__name__)


@app.post("/upload")
def upload():
    '''
    Reads the XML from the incoming request.
    Parse it and return.
    '''
    # Read the XML from the request
    xml_data = request.data

    # Parse the XML data
    root = ET.fromstring(xml_data)

    # Process the XML data as needed
    # For example, you can extract specific elements or attributes
    # and perform further operations

    # Return a response
    return "XML data received and processed successfully"


if __name__ == "__main__":
    app.run(debug=True)