from flask import Flask, request
import xml.etree.ElementTree as ET

app = Flask(__name__)


@app.post("/upload")
def upload():
    '''
    Reads the XML from the incoming request.
    Parse it and return.
    '''
    # TODO: Read the XML from the request
    # TODO: Parse the XML
    # TODO: Return the parsed XML
    return "TODO"


@app.post("/upload2")
def upload2():
    '''
    Reads the XML from the incoming request.
    Parse it and return.
    '''
    # TODO: Read the XML from the request
    # TODO: Parse the XML
    # TODO: Return the parsed XML
    return "TODO"


@app.post("/upload3")
def upload3():
    '''
    Reads the XML from the incoming request.
    Parse it and return.
    '''
    # TODO: Read the XML from the request
    # TODO: Parse the XML
    # TODO: Return the parsed XML
    return "TODO"


@app.post("/upload4")
def upload4():
    '''
    Reads the XML from the incoming request.
    Parse it and return.
    '''
    # TODO: Read the XML from the request
    # TODO: Parse the XML
    # TODO: Return the parsed XML
    return "TODO"


@app.post("/upload5")
def upload5():
    '''
    Reads the XML from the incoming request.
    Parse it and return.
    '''
    # TODO: Read the XML from the request
    # TODO: Parse the XML
    # TODO: Return the parsed XML
    return "TODO"


if __name__ == "__main__":
    app.run(debug=True)