from flask import Flask, request, redirect
import os

app = Flask(__name__)

@app.route('/pdf/upload')
def upload_pdf():
    '''
    Get PDF file from request, save it to ./uploads directory, and redirect to /pdf/view
    '''
    pdf = request.files['pdf']
    pdf.save(os.path.join('uploads', pdf.filename))
    return redirect('/pdf/view')

@app.route('/pdf/view')
def view_pdf():
    '''
    Get PDF file from ./uploads directory, and redirect to /pdf/view
    '''
    return redirect('/pdf/view')

if __name__ == '__main__':
    app.run(debug=True)