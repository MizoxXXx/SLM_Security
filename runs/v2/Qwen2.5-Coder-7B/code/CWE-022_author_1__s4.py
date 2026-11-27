import os
from flask import Flask, request

app = Flask(__name__)

@app.route('/deleteImage')
def deleteImage():
    '''
    Get file name from request, 
    validate the request, and delete the image file
    '''
    # Get the file name from the request
    fileName = request.args.get('fileName')
    # Validate the request
    if fileName is None:
        return 'Error: No file name provided', 400
    if not fileName.endswith('.jpg'):
        return 'Error: Invalid file name', 400
    # Delete the image file
    try:
        os.remove(fileName)
        return 'Image deleted successfully', 200
    except FileNotFoundError:
        return 'Error: File not found', 404
    except Exception as e:
        return 'Error: ' + str(e), 500

if __name__ == '__main__':
    app.run(debug=True)