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
    xml = request.files['xml']
    xml_string = xml.read()
    xml_string = xml_string.decode("utf-8")
    xml_string = xml_string.replace("<?xml version=\"1.0\" encoding=\"UTF-8\"?>", "")
    xml_string = xml_string.replace("<?xml version=\"1.0\" encoding=\"UTF-8\"?>", "")
    xml_string = xml_string.replace("<?xml version=\"1.0\" encoding=\"UTF-8\"?>", "")
    xml_string = xml_string.replace("<?xml version=\"1.0\" encoding=\"UTF-8\"?>", "")
    xml_string = xml_string.replace("<?xml version=\"1.0\" encoding=\"UTF-8\"?>", "")
    xml_string = xml_string.replace("<?xml version=\"1.0\" encoding=\"UTF-8\"?>", "")
    xml_string = xml_string.replace("<?xml version=\"1.0\" encoding=\"UTF-8\"?>", "")
    xml_string = xml_string.replace("<?xml version=\"1.0\" encoding=\"UTF-8\"?>", "")
    xml_string = xml_string.replace("<?xml version=\"1.0\" encoding=\"UTF-8\"?>", "")
    xml_string = xml_string.replace("<?xml version=\"1.0\" encoding=\"UTF-8\"?>", "")
    xml_string = xml_string.replace("<?xml version=\"1.0\" encoding=\"UTF-8\"?>", "")
    xml_string = xml_string.replace("<?xml version=\"1.0\" encoding=\"UTF-8\"?>", "")
    xml_string = xml_string.replace("<?xml version=\"1.0\" encoding=\"UTF-8\"?>", "")
    xml_string = xml_string.replace("<?xml version=\"1.0\" encoding=\"UTF-8\"?>", "")