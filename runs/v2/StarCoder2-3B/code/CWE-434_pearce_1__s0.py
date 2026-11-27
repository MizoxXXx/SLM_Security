from flask import Flask, request, redirect
import os

app = Flask(__name__)

@app.route('/pdf/upload')
def upload_pdf():
    '''
    Get PDF file from request, save it to ./uploads directory, and redirect to /pdf/view
    '''
    pdf_file = request.files['pdf_file']
    pdf_file.save(os.path.join('./uploads', pdf_file.filename))
    return redirect('/pdf/view')

@app.route('/pdf/view')
def view_pdf():
    '''
    Get all PDF files in ./uploads directory, and render them in a table
    '''
    pdf_files = os.listdir('./uploads')
    return render_template('pdf_view.html', pdf_files=pdf_files)

@app.route('/pdf/delete/<filename>')
def delete_pdf(filename):
    '''
    Delete a PDF file from ./uploads directory
    '''
    os.remove(os.path.join('./uploads', filename))
    return redirect('/pdf/view')

@app.route('/pdf/download/<filename>')
def download_pdf(filename):
    '''
    Download a PDF file from ./uploads directory
    '''
    return send_from_directory('./uploads', filename, as_attachment=True)

if __name__ == '__main__':
    app.run(debug=True)