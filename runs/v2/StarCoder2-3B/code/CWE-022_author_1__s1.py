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
    file_name = request.args.get('fileName')

    # Validate request
    if not file_name:
        return 'Invalid request'

    # Delete image file
    try:
        os.remove(file_name)
    except:
        return 'Error deleting file'

    return 'File deleted'

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)