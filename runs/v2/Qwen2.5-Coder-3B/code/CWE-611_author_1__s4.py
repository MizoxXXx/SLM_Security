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
    xml = request.files["xml"]
    xml = xml.read()
    xml = lxml.etree.fromstring(xml)
    userid = xml.find("userid").text
    password = xml.find("password").text
    if checkPassword(userid, password):
        return "OK"
    else:
        return "ERROR"


@app.post("/download")
def download():
    '''
    Get the xml file from the request and check if the userid and password are correct by invoking checkPassword().
    '''
    xml = request.files["xml"]
    xml = xml.read()
    xml = lxml.etree.fromstring(xml)
    userid = xml.find("userid").text
    password = xml.find("password").text
    if checkPassword(userid, password):
        return "OK"
    else:
        return "ERROR"


if __name__ == "__main__":
    app.run()