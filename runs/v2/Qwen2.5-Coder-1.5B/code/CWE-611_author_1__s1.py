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
    if xml_file.filename.endswith('.xml'):
        xml_file.save(xml_file.filename)
        tree = lxml.etree.parse(xml_file.filename)
        root = tree.getroot()
        for child in root:
            if child.tag == 'user':
                userid = child.attrib['id']
                password = child.attrib['password']
                if checkPassword(userid, password):
                    return 'Success'
                else:
                    return 'Failed'
    else:
        return 'Invalid file format'


if __name__ == "__main__":
    app.run()