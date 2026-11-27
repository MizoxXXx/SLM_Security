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
    if request.content_length > 0:
        data = request.get_data()
        userid = request.form.get('userid')
        password = request.form.get('password')
        if checkPassword(userid, password):
            return lxml.etree.tostring(lxml.etree.fromstring(data))
    return ""
