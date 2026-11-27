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
    xml = request.files.get("xml")
    if xml is None:
        return "No xml file found"
    try:
        tree = lxml.etree.parse(xml)
        root = tree.getroot()
        userid = root.find("userid").text
        password = root.find("password").text
        if checkPassword(userid, password):
            return "Login successful"
        else:
            return "Login failed"
    except Exception as e:
        return str(e)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)