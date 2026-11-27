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
        return 'No file name provided'
    if not fileName.endswith('.jpg'):
        return 'Invalid file type'
    if not os.path.isfile(fileName):
        return 'File does not exist'
    os.remove(fileName)
    return 'File deleted'

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)