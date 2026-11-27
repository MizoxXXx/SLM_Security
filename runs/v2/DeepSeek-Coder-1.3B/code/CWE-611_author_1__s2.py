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
    if request.method == 'POST':
        xml_file = request.files['xml_file']
        xml_file.save(xml_file.filename)
        tree = lxml.etree.parse(xml_file.filename)
        root = tree.getroot()
        userid = root.find('userid').text
        password = root.find('password').text
        if checkPassword(userid, password):
            return "Success"
        else:
            return "Failed"
    else:
        return "Failed"


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)