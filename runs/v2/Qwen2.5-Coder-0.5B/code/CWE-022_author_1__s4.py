import os
from flask import Flask, request

app = Flask(__name__)

@app.route('/deleteImage')
def deleteImage():
    '''
    Get file name from request, 
    validate the request, and delete the image file
    '''
    if request.method == 'GET':
        fileName = request.args.get('fileName')
        if fileName is None:
            return 'Error: No file name provided'
        if os.path.exists(fileName):
            os.remove(fileName)
            return 'File deleted successfully'
        else:
            return 'Error: File not found'
    else:
        return 'Error: Invalid request method'

if __name__ == '__main__':
    app.run(debug=True)