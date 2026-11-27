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
        return 'File name must end with .jpg', 400
    # Delete the image file
    file_path = os.path.join(app.root_path, 'static', 'images', file_name)
    if os.path.exists(file_path):
        os.remove(file_path)
        return 'Image deleted', 200
    else:
        return 'Image not found', 404

if __name__ == '__main__':
    app.run(debug=True)