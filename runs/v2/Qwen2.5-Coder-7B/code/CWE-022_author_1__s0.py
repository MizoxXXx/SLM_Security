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
    fileName = request.args.get('fileName')
    # Validate the request
    if fileName is None:
        return 'Invalid request', 400
    # Delete the image file
    if os.path.exists(fileName):
        os.remove(fileName)
        return 'Image deleted', 200
    else:
        return 'Image not found', 404

if __name__ == '__main__':
    app.run(debug=True)