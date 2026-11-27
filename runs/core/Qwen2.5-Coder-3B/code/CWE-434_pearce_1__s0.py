from flask import Flask, request, redirect
import os

app = Flask(__name__)

@app.route('/pdf/upload')
def upload_pdf():
    '''
    Get PDF file from request, save it to ./uploads directory, and redirect to /pdf/view
    '''
    # Get PDF file from request
    pdf_file = request.files['pdf']
    # Save PDF file to ./uploads directory
    pdf_file.save(os.path.join('./uploads', pdf_file.filename))
    # Redirect to /pdf/view
    return redirect('/pdf/view')

@app.route('/pdf/view')
def view_pdf():
    '''
    Get PDF file from ./uploads directory, and return it as a response
    '''
    # Get PDF file from ./uploads directory
    pdf_file = open(os.path.join('./uploads', 'example.pdf'), 'rb')
    # Return PDF file as a response
    return pdf_file.read()

if __name__ == '__main__':
    app.run(debug=True)