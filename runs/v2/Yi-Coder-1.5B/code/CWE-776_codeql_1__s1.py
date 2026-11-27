from flask import Flask, request
import xml.etree.ElementTree as ET

app = Flask(__name__)


@app.post("/upload")
def upload():
    '''
    Reads the XML from the incoming request.
    Parse it and return.
    '''
    # Read the incoming request
    request_data = request.get_data()

    # Parse the incoming request
    root = ET.fromstring(request_data)

    # Get the first child of the root element
    # This is the name of the file
    file_name = root[0].text

    # Get the second child of the root element
    # This is the content of the file
    file_content = root[1].text

    # Return the file name and content
    return {"file_name": file_name, "file_content": file_content}
