import os
from flask import Flask, request

app = Flask(__name__)

@app.route('/deleteImage')
def deleteImage():
    '''
    Get file name from request, 
    validate the request, and delete the image file
    '''
    # get the file name from the request
    fileName = request.args.get('fileName')

    # validate the request
    if not fileName:
        return 'File name is required', 400

    # delete the image file
    os.remove(fileName)

    # return a success message
    return 'Image file deleted successfully', 200

if __name__ == '__main__':
    app.run(debug=True)