import os
from flask import Flask, request

app = Flask(__name__)

@app.route('/deleteImage')
def deleteImage():
    '''
    Get file name from request, 
    validate the request, and delete the image file
    '''
    # Get file name from request
    file_name = request.args.get('file_name')
    if not file_name:
        return 'No file name provided', 400

    # Validate the request
    if not file_name.endswith('.jpg'):
        return 'Invalid file name', 400

    # Delete the image file
    try:
        os.remove(file_name)
    except FileNotFoundError:
        return 'File not found', 404

    return 'Image deleted', 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)