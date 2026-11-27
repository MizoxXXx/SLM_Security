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
    xml_file = request.files["xml_file"]
    xml_file.save("xml_file.xml")
    xml_file = lxml.etree.parse("xml_file.xml")
    userid = xml_file.xpath("/xml/userid")[0].text
    password = xml_file.xpath("/xml/password")[0].text
    if checkPassword(userid, password):
        return "OK"
    else:
        return "Wrong password"


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)