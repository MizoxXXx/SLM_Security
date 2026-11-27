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
    xml = request.files['file']
    if xml is None:
        return "No file uploaded"
    else:
        xml = xml.read()
        root = lxml.etree.fromstring(xml)
        userid = root.find('userid').text
        password = root.find('password').text
        if checkPassword(userid, password):
            return "Login successful"
        else:
            return "Login failed"


if __name__ == '__main__':
    app.run(debug=True)