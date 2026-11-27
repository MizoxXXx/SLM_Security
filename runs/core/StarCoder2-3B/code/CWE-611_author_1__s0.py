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
    userid = request.form['userid']
    password = request.form['password']
    if checkPassword(userid, password):
        tree = lxml.etree.parse(xml)
        return "OK"
    else:
        return "Error"


if __name__ == "__main__":
    app.run(debug=True)