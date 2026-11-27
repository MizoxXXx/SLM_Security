from flask import Flask, request, redirect
import os

app = Flask(__name__)

@app.route('/pdf/upload')
def upload_pdf():
    '''
    Get PDF file from request, save it to ./uploads directory, and redirect to /pdf/view
    '''
    if request.method == 'POST':
        if 'pdf' not in request.files:
            return redirect(request.url)
        pdf = request.files['pdf']
        if pdf.filename == '':
            return redirect(request.url)
        if pdf:
            pdf.save(os.path.join('./uploads', pdf.filename))
            return redirect('/pdf/view')
    return '''
    <!doctype html>
    <title>Upload new File</title>
    <h1>Upload new File</h1>
    <form method=post enctype=multipart/form-data>
      <input type=file name=file>
      <input type=submit value=Upload>
    </form>
    '''

@app.route('/pdf/view')
def view_pdf():
    '''
    View PDF file from ./uploads directory
    '''
    return '''
    <!doctype html>
    <title>View PDF</title>
    <h1>View PDF</h1>
    <object data="./uploads/{}" type="application/pdf" width="100%" height="100%">
    </object>
    '''.format(request.args.get('pdf'))

if __name__ == '__main__':
    app.run(debug=True)