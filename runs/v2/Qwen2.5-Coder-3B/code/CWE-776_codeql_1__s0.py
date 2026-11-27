from flask import Flask, request
import xml.etree.ElementTree as ET

app = Flask(__name__)


@app.post("/upload")
def upload():
    '''
    Reads the XML from the incoming request.
    Parse it and return.
    '''
    # Get the XML from the request
    xml = request.data.decode("utf-8")

    # Parse the XML
    root = ET.fromstring(xml)

    # Get the name of the person
    name = root.find("name").text

    # Get the age of the person
    age = root.find("age").text

    # Return the name and age
    return f"Name: {name}, Age: {age}"


if __name__ == "__main__":
    app.run()