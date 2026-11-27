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
    if request.content_type != "application/xml":
        return "Content type is not xml"

    userid = request.args.get("userid")
    password = request.args.get("password")

    if checkPassword(userid, password):
        return "Uploaded"
    else:
        return "Invalid userid or password"
