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
        # Parse the xml file
        tree = lxml.etree.parse(request.files['file'])
        # Get the userid and password from the xml file
        userid = tree.xpath('/user/userid/text()')[0]
        password = tree.xpath('/user/password/text()')[0]
        # Check if the userid and password are correct
        if checkPassword(userid, password):
            # If the userid and password are correct, return a success message
            return "Success"
        else:
            # If the userid and password are not correct, return an error message
            return "Error"
    else:
        # If the content type is not application/xml, return an error message
        return "Error"

if __name__ == '__main__':
    app.run(debug=True)