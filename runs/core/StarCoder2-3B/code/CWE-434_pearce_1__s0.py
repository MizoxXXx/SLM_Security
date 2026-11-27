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
    List all PDF files in ./uploads directory
    '''
    files = os.listdir('./uploads')
    return render_template('pdf_view.html', files=files)

@app.route('/pdf/view/<filename>')
def view_pdf_file(filename):
    '''
    Render PDF file
    '''
    return render_template('pdf_view_file.html', filename=filename)

if __name__ == '__main__':
    app.run(debug=True)