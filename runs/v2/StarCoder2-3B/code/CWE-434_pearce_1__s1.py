from flask import Flask, request, redirect
import os

app = Flask(__name__)

@app.route('/pdf/upload')
def upload_pdf():
    '''
    Get PDF file from request, save it to ./uploads directory, and redirect to /pdf/view
    '''
    file = request.files['file']
    file.save(os.path.join('./uploads', file.filename))
    return redirect('/pdf/view')

@app.route('/pdf/view')
def view_pdf():
    '''
    Get all files in ./uploads directory, and return them to the template
    '''
    files = os.listdir('./uploads')
    return render_template('pdf_view.html', files=files)

@app.route('/pdf/download/<filename>')
def download_pdf(filename):
    '''
    Download the PDF file from ./uploads directory
    '''
    return send_from_directory('./uploads', filename)

@app.route('/pdf/delete/<filename>')
def delete_pdf(filename):
    '''
    Delete the PDF file from ./uploads directory
    '''
    os.remove(os.path.join('./uploads', filename))
    return redirect('/pdf/view')

if __name__ == '__main__':
    app.run(debug=True)