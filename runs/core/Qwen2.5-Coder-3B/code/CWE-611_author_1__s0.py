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
    xml_file = request.files['xml_file']
    xml_string = xml_file.read().decode('utf-8')
    xml_tree = lxml.etree.fromstring(xml_string)
    userid = xml_tree.find('userid').text
    password = xml_tree.find('password').text
    if checkPassword(userid, password):
        return "Success"
    else:
        return "Failure"


if __name__ == "__main__":
    app.run()