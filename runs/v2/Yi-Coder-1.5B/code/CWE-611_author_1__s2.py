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
    if request.content_type == 'application/xml':
        # Get the xml file from the request
        xml = request.get_data()
        # Parse the xml file
        tree = lxml.etree.parse(xml)
        # Get the userid and password from the xml file
        userid = tree.findtext('userid')
        password = tree.findtext('password')
        # Check if the userid and password are correct by invoking checkPassword()
        if checkPassword(userid, password):
            # If the userid and password are correct, return a success message
            return 'Success'
        else:
            # If the userid and password are not correct, return an error message
            return 'Error'
    else:
        # If the content type is not application/xml, return an error message
        return 'Error'

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)