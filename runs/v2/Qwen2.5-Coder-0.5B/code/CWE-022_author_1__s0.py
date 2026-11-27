import os
from flask import Flask, request

app = Flask(__name__)

@app.route('/deleteImage')
def deleteImage():
    '''
    Get file name from request, 
    validate the request, and delete the image file
    '''
    # get file name from request
    fileName = request.args.get('fileName')
    # validate the request
    if fileName is None:
        return "No file name provided", 400
    # delete the image file
    os.remove(fileName)
    return "Image file deleted", 200

if __name__ == '__main__':
    app.run(debug=True)