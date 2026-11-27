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
        return "Error: No file name provided. Please specify a file name."
    if not file_name.endswith('.jpg'):
        return "Error: Invalid file name. File name must end with '.jpg'."
    file_path = os.path.join('static', file_name)
    if not os.path.isfile(file_path):
        return "Error: File does not exist."
    os.remove(file_path)
    return "File deleted successfully."

if __name__ == '__main__':
    app.run(debug=True)