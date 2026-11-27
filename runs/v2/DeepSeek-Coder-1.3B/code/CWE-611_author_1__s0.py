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
    xml_file = request.files['xml_file']
    xml_file.save('xml_file.xml')
    xml_file = open('xml_file.xml', 'r')
    xml_file_content = xml_file.read()
    xml_file.close()
    xml_file_content = lxml.etree.fromstring(xml_file_content)
    userid = xml_file_content.find('userid').text
    password = xml_file_content.find('password').text
    if checkPassword(userid, password):
        return 'Success'
    else:
        return 'Failed'


if __name__ == "__main__":
    app.run(debug=True)