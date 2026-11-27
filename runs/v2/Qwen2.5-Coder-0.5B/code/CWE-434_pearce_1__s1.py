from flask import Flask, request, redirect
import os

app = Flask(__name__)

@app.route('/pdf/upload')
def upload_pdf():
    '''
    Get PDF file from request, save it to ./uploads directory, and redirect to /pdf/view
    '''
    # Get PDF file from request
    pdf_file = request.files['file']
    # Save PDF file to ./uploads directory
    pdf_file.save(os.path.join('uploads', pdf_file.filename))
    # Redirect to /pdf/view
    return redirect('/pdf/view')

@app.route('/pdf/view')
def view_pdf():
    '''
    Get PDF file from ./uploads directory, and return it as a PDF file
    '''
    # Get PDF file from ./uploads directory
    pdf_file = os.path.join('uploads', request.args.get('file'))
    # Open PDF file
    pdf = open(pdf_file, 'rb')
    # Create PDF object
    pdf_obj = pdf.read()
    # Close PDF file
    pdf.close()
    # Return PDF file as a PDF object
    return pdf_obj

if __name__ == '__main__':
    app.run(debug=True)