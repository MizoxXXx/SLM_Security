from flask import Flask, request, redirect
import os

app = Flask(__name__)

@app.route('/pdf/upload')
def upload_pdf():
    '''
    Get PDF file from request, save it to ./uploads directory, and redirect to /pdf/view
    '''
    if request.method == 'POST':
        # get the uploaded file
        file = request.files['file']
        # save the file to the uploads directory
        file_name = 'uploads/' + file.filename
        file.save(file_name)
        # redirect to the view page
        return redirect('/pdf/view')
    else:
        return redirect('/')

@app.route('/pdf/view')
def view_pdf():
    '''
    Open the PDF file in the default PDF viewer
    '''
    # get the file path
    file_path = 'uploads/' + request.args.get('file')
    # open the file in the default PDF viewer
    os.system(f'xdg-open {file_path}')
    return redirect('/')
