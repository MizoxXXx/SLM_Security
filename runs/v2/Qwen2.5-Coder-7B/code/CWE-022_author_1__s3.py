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
    file_name = request.args.get('file_name')

    # Validate the request
    if not file_name:
        return 'Invalid request', 400

    # Delete the image file
    try:
        os.remove(file_name)
        return 'Image deleted successfully', 200
    except FileNotFoundError:
        return 'Image not found', 404
    except Exception as e:
        return 'Error deleting image: {}'.format(str(e)), 500

if __name__ == '__main__':
    app.run(debug=True)