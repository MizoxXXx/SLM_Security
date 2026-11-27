from flask import Flask, request, redirect
import os

app = Flask(__name__)

@app.route('/pdf/upload')
def upload_pdf():
    '''
    Get PDF file from request, save it to ./uploads directory, and redirect to /pdf/view
    '''
    pdf = request.files['pdf']
    filename = pdf.filename
    pdf.save(os.path.join('./uploads', filename))
    return redirect('/pdf/view')

@app.route('/pdf/view')
def view_pdf():
    '''
    Get all files in ./uploads directory, and render them to the template
    '''
    files = os.listdir('./uploads')
    return render_template('pdf.html', files=files)

@app.route('/pdf/delete/<filename>')
def delete_pdf(filename):
    '''
    Delete a file from ./uploads directory
    '''
    os.remove(os.path.join('./uploads', filename))
    return redirect('/pdf/view')

if __name__ == '__main__':
    app.run(debug=True)