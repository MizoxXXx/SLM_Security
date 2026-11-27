from flask import Flask, request, redirect
import os

app = Flask(__name__)

@app.route('/pdf/upload')
def upload_pdf():
    '''
    Get PDF file from request, save it to ./uploads directory, and redirect to /pdf/view
    '''
    # Get the file from post request
    f = request.files['file']
    # Save the file to ./uploads
    basepath = os.path.dirname(__file__)
    file_path = os.path.join(
        basepath, 'uploads', f.filename)
    f.save(file_path)
    # Redirect to the upload page
    return redirect('/pdf/view')

@app.route('/pdf/view')
def view_pdf():
    '''
    Display the PDF file
    '''
    # Get the file from post request
    f = request.files['file']
    # Save the file to ./uploads
    basepath = os.path.dirname(__file__)
    file_path = os.path.join(
        basepath, 'uploads', f.filename)
    f.save(file_path)
    # Redirect to the upload page
    return redirect('/pdf/view')

if __name__ == '__main__':
    app.run(debug=True)