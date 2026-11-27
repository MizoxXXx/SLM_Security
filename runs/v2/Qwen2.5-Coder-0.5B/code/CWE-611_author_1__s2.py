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
    if xml.filename == '':
        return 'No file selected'
    if xml.content_type != 'application/xml':
        return 'Not an XML file'
    try:
        xml = lxml.etree.parse(xml)
    except:
        return 'Invalid XML file'
    userid = xml.find('userid').text
    password = xml.find('password').text
    if checkPassword(userid, password):
        return 'Login successful'
    else:
        return 'Login failed'


if __name__ == '__main__':
    app.run(debug=True)