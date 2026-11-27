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
        file_path = os.path.join(app.config['UPLOADS_FOLDER'], request.files['file'].filename)
        request.files['file'].save(file_path)

        # Redirect to /pdf/view
        return redirect(url_for('pdf.view', file_path=file_path))

@app.route('/pdf/view/<file_path>')
def view_pdf(file_path):
    '''
    View PDF file
    '''
    return render_template('view.html', file_path=file_path)
