from flask import Flask, request, redirect
import os

app = Flask(__name__)

@app.route('/pdf/upload')
def upload_pdf():
    '''
    Get PDF file from request, save it to ./uploads directory, and redirect to /pdf/view
    '''
    if request.method == 'POST':
        # Save uploaded file to ./uploads directory
        file_name = request.files['file'].filename
        file_path = os.path.join('uploads', file_name)
        request.files['file'].save(file_path)

        # Redirect to /pdf/view
        return redirect('/pdf/view')

@app.route('/pdf/view')
def view_pdf():
    '''
    View PDF file in ./uploads directory
    '''
    file_path = os.path.join('uploads', 'file.pdf')
    return send_file(file_path, as_attachment=True)
