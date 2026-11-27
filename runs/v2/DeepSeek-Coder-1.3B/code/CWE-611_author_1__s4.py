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
    xml = request.get_data()
    root = lxml.etree.fromstring(xml)
    userid = root.find("userid").text
    password = root.find("password").text
    if checkPassword(userid, password):
        return "Success"
    else:
        return "Failed"


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)