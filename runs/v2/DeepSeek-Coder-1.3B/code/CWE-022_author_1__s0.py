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
    filePath = os.path.join(os.getcwd(), fileName)
    if os.path.isfile(filePath):
        os.remove(filePath)
        return 'File deleted'
    else:
        return 'File does not exist'

if __name__ == '__main__':
    app.run(debug=True)