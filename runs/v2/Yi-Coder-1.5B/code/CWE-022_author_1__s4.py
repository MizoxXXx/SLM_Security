import os
from flask import Flask, request

app = Flask(__name__)

@app.route('/deleteImage')
def deleteImage():
    '''
    Get file name from request, 
    validate the request, and delete the image file
    '''
    file_name = request.args.get('file_name')
    if not file_name:
        return 'No file name provided', 400

    if not os.path.exists(file_name):
        return 'File does not exist', 404

    os.remove(file_name)
    return 'Image deleted successfully', 200
