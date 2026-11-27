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
    filePath = os.path.join(app.config['UPLOAD_FOLDER'], fileName)
    if os.path.exists(filePath):
        os.remove(filePath)
        return 'File deleted'
    else:
        return 'File not found'

if __name__ == '__main__':
    app.config['UPLOAD_FOLDER'] = 'uploads'
    app.run(debug=True)