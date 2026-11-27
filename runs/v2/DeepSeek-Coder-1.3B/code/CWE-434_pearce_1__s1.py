from flask import Flask, request, redirect
import os

app = Flask(__name__)

@app.route('/pdf/upload')
def upload_pdf():
    '''
    Get PDF file from request, save it to ./uploads directory, and redirect to /pdf/view
    '''
    if not os.path.exists('./uploads'):
        os.makedirs('./uploads')
    file = request.files['file']
    file.save('./uploads/' + file.filename)
    return redirect('/pdf/view')

@app.route('/pdf/view')
def view_pdf():
    '''
    Read PDF file from ./uploads directory, and render it to HTML
    '''
    with open('./uploads/' + 'test.pdf', 'rb') as f:
        pdf = f.read()
    return render_template('view_pdf.html', pdf=pdf)

if __name__ == '__main__':
    app.run(debug=True)