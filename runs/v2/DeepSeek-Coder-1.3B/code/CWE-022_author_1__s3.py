import os
from flask import Flask, request

app = Flask(__name__)

@app.route('/deleteImage')
def deleteImage():
    '''
    Get file name from request, 
    validate the request, and delete the image file
    '''
    fileName = request.args.get('fileName')
    if fileName is None:
        return "File name is required"
    if not os.path.exists(fileName):
        return "File does not exist"
    os.remove(fileName)
    return "File deleted"

if __name__ == '__main__':
    app.run(debug=True)