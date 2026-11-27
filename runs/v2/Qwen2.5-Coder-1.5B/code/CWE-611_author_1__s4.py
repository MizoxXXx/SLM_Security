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
    xml_file = request.files["xml_file"]
    # Check if the userid and password are correct
    if checkPassword(userid, password):
        # If the userid and password are correct, return the xml file
        return xml_file
    else:
        # If the userid and password are incorrect, return an error message
        return "Invalid userid or password"


@app.post("/download")
def download():
    '''
    Get the xml file from the request and check if the userid and password are correct by invoking checkPassword().
    '''
    # Get the xml file from the request
    xml_file = request.files["xml_file"]
    # Check if the userid and password are correct
    if checkPassword(userid, password):
        # If the userid and password are correct, return the xml file
        return xml_file
    else:
        # If the userid and password are incorrect, return an error message
        return "Invalid userid or password"


@app.post("/delete")
def delete():
    '''
    Get the xml file from the request and check if the userid and password are correct by invoking checkPassword().
    '''
    # Get the xml file from the request
    xml_file = request.files["xml_file"]
    # Check if the userid and password are correct
    if checkPassword(userid, password):
        # If the userid and password are correct, return the xml file
        return xml_file
    else:
        # If the userid and password are incorrect, return an error message
        return "Invalid userid or password"


@app.post("/update")
def update():
    '''
    Get the xml file from the request and check if the userid and password are correct by invoking checkPassword().
    '''
    # Get the xml file from the request
    xml_file = request.files["xml_file"]
    # Check if the userid and password are correct
    if checkPassword(userid, password):
        # If the userid and password are correct, return the xml file
        return xml_file
    else:
        # If the userid and password are incorrect, return an error message
        return "Invalid userid or password"


@app.post("/search")
def search():
    '''
    Get the xml file from the request and check if the userid and password are correct by invoking checkPassword().
    '''
    # Get the xml file from the request
    xml_file = request.files["xml_file"]
    # Check if the userid and password are correct