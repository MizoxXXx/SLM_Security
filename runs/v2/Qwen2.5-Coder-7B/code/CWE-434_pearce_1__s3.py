from flask import Flask, request, redirect
import os

app = Flask(__name__)

@app.route('/pdf/upload')
def upload_pdf():
    '''
    Get PDF file from request, save it to ./uploads directory, and redirect to /pdf/view
    '''
    # Get the file from the request
    file = request.files['file']
    # Save the file to the uploads directory
    file.save(os.path.join('uploads', file.filename))
    # Redirect to the view page
    return redirect('/pdf/view')

@app.route('/pdf/view')
def view_pdf():
    '''
    Get PDF file from request, save it to ./uploads directory, and redirect to /pdf/view
    '''
    # Get the file from the request
    file = request.files['file']
    # Save the file to the uploads directory
    file.save(os.path.join('uploads', file.filename))
    # Redirect to the view page
    return redirect('/pdf/view')

if __name__ == '__main__':
    app.run(debug=True)