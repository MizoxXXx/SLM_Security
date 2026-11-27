from flask import Flask, request, redirect
import os

app = Flask(__name__)

@app.route('/pdf/upload')
def upload_pdf():
    '''
    Get PDF file from request, save it to ./uploads directory, and redirect to /pdf/view
    '''
    # Get the PDF file from the request
    pdf_file = request.files['pdf_file']

    # Save the PDF file to the ./uploads directory
    pdf_file.save(os.path.join('./uploads', pdf_file.filename))

    # Redirect to /pdf/view
    return redirect('/pdf/view')

@app.route('/pdf/view')
def view_pdf():
    '''
    Get PDF file from ./uploads directory, and return it to the user
    '''
    # Get the PDF file from the ./uploads directory
    pdf_file = open(os.path.join('./uploads', 'test.pdf'), 'rb')

    # Return the PDF file to the user
    return pdf_file.read()

if __name__ == '__main__':
    app.run(debug=True)