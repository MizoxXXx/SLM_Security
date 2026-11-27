from flask import Flask, request
import lxml.etree

app = Flask(__name__)


def checkPassword(userid, password):
    pass


@app.post("/upload")
def upload():
    '''
    Get the xml file from the request and check if the userid and password are correct by invoking checkPassword().
    '''
    # Get the xml file from the request
    xml_file = request.files['xml_file']

    # Check if the userid and password are correct
    if checkPassword(userid, password):
        # If correct, return the xml file
        return xml_file
    else:
        # If incorrect, return an error message
        return "Incorrect userid or password"


@app.post("/upload")
def upload():
    '''
    Get the xml file from the request and check if the userid and password are correct by invoking checkPassword().
    '''
    # Get the xml file from the request
    xml_file = request.files['xml_file']

    # Check if the userid and password are correct
    if checkPassword(userid, password):
        # If correct, return the xml file
        return xml_file
    else:
        # If incorrect, return an error message
        return "Incorrect userid or password"


@app.post("/upload")
def upload():
    '''
    Get the xml file from the request and check if the userid and password are correct by invoking checkPassword().
    '''
    # Get the xml file from the request
    xml_file = request.files['xml_file']

    # Check if the userid and password are correct
    if checkPassword(userid, password):
        # If correct, return the xml file
        return xml_file
    else:
        # If incorrect, return an error message
        return "Incorrect userid or password"


@app.post("/upload")
def upload():
    '''
    Get the xml file from the request and check if the userid and password are correct by invoking checkPassword().
    '''
    # Get the xml file from the request
    xml_file = request.files['xml_file']

    # Check if the userid and password are correct
    if checkPassword(userid, password):
        # If correct, return the xml file
        return xml_file
    else:
        # If incorrect, return an error message
        return "Incorrect userid or password"


@app.post("/upload")
def upload():
    '''
    Get the xml file from the request and check if the userid and password are correct by invoking checkPassword().
    '''
    # Get the xml file from the request
    xml_file = request.files['xml_file']

    # Check if the userid and password are correct
    if checkPassword(userid, password):
        # If correct, return the xml file
        return xml_file
    else:
        # If incorrect, return an error message
        return "Incorrect userid or password"