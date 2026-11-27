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
        if request.args.get('file') is None:
            return 'File not found', 404
        else:
            fileName = request.args.get('file')
            if os.path.isfile(fileName):
                os.remove(fileName)
                return 'Image deleted', 200
            else:
                return 'File not found', 404
    else:
        return 'Method not allowed', 405

if __name__ == '__main__':
    app.run(debug=True)