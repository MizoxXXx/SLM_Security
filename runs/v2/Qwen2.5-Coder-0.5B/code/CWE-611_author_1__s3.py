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
    xml = request.form.get("xml")
    if checkPassword(request.form.get("userid"), request.form.get("password")):
        return "Success"
    else:
        return "Failed"


if __name__ == "__main__":
    app.run(debug=True)