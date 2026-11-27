from flask import Flask, request, redirect
import os

app = Flask(__name__)

@app.route('/pdf/upload')
def upload_pdf():
    '''
    Get PDF file from request, save it to ./uploads directory, and redirect to /pdf/view
    '''
    pdf_file = request.files['pdf_file']
    pdf_file.save(os.path.join('./uploads', pdf_file.filename))
    return redirect('/pdf/view')

@app.route('/pdf/view')
def view_pdf():
    '''
    Get PDF file from ./uploads directory, and return it to the user
    '''
    pdf_file = os.path.join('./uploads', 'example.pdf')
    return open(pdf_file, 'rb').read()