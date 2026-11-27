from flask import Flask, request, redirect
import os

app = Flask(__name__)

@app.route('/pdf/upload')
def upload_pdf():
    '''
    Get PDF file from request, save it to ./uploads directory, and redirect to /pdf/view
    '''
    if request.method == 'POST':
        # get file from request
        file = request.files['file']
        # save file to ./uploads directory
        file.save(os.path.join('uploads', file.filename))
        # redirect to /pdf/view
        return redirect('/pdf/view')
    else:
        # if request method is not POST, return 400 Bad Request
        return 'Bad Request', 400

@app.route('/pdf/view')
def view_pdf():
    '''
    View PDF file in ./uploads directory
    '''
    # get file path from ./uploads directory
    file_path = os.path.join('uploads', 'file.pdf')
    # open file in read mode
    with open(file_path, 'rb') as file:
        # return file contents as PDF
        return file.read()
