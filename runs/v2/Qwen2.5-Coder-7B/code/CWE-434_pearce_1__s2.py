from flask import Flask, request, redirect
import os

app = Flask(__name__)

@app.route('/pdf/upload')
def upload_pdf():
    '''
    Get PDF file from request, save it to ./uploads directory, and redirect to /pdf/view
    '''
    if request.method == 'GET':
        # Get PDF file from request
        pdf_file = request.files['pdf_file']
        # Save PDF file to ./uploads directory
        pdf_file.save(os.path.join('./uploads', pdf_file.filename))
        # Redirect to /pdf/view
        return redirect('/pdf/view')

@app.route('/pdf/view')
def view_pdf():
    '''
    Get PDF file from ./uploads directory, and return it to the user
    '''
    if request.method == 'GET':
        # Get PDF file from ./uploads directory
        pdf_file = os.path.join('./uploads', pdf_file.filename)
        # Return PDF file to the user
        return pdf_file