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
    xml_file = request.files['file']
    # Parse the xml file
    xml_tree = lxml.etree.parse(xml_file)
    # Get the userid and password from the xml file
    userid = xml_tree.xpath('//userid/text()')[0]
    password = xml_tree.xpath('//password/text()')[0]
    # Check if the userid and password are correct
    if checkPassword(userid, password):
        # Return a success message
        return 'Success'
    else:
        # Return a failure message
        return 'Failure'