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
    if file_name is None:
        return "Error: file_name is not provided"
    file_path = os.path.join('static', file_name)
    if os.path.exists(file_path):
        os.remove(file_path)
        return "Image deleted successfully"
    else:
        return "Error: Image not found"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)