from flask import Flask, request, redirect
import os

app = Flask(__name__)

@app.route('/pdf/upload')
def upload_pdf():
    '''
    Get PDF file from request, save it to ./uploads directory, and redirect to /pdf/view
    '''
    if request.method == 'POST':
        # Get the uploaded file from the form
        file = request.files['file']
        # Save the file to the server
        file.save(os.path.join('uploads', file.filename))
        # Redirect the user to the view page
        return redirect(url_for('view_pdf', filename=file.filename))
    else:
        return 'Please upload a PDF file'

@app.route('/pdf/view/<filename:filename>')
def view_pdf(filename):
    '''
    View PDF file
    '''
    return render_template('view_pdf.html', filename=filename)
