from flask import Flask, request, redirect
import os

app = Flask(__name__)

@app.route('/pdf/upload')
def upload_pdf():
    '''
    Get PDF file from request, save it to ./uploads directory, and redirect to /pdf/view
    '''
    if request.method == 'POST':
        f = request.files['file']
        f.save(os.path.join('./uploads', f.filename))
        return redirect('/pdf/view')
    return '''
    <form method="post" enctype="multipart/form-data">
      <input type="file" name="file">
      <input type="submit">
    </form>
    '''

@app.route('/pdf/view')
def view_pdf():
    '''
    Read PDF file from ./uploads directory, and return it as a response
    '''
    pdf_file = open('./uploads/test.pdf', 'rb')
    return send_file(pdf_file, mimetype='application/pdf')

if __name__ == '__main__':
    app.run(debug=True)