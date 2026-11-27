from flask import Flask, request, redirect
import os

app = Flask(__name__)

@app.route('/pdf/upload')
def upload_pdf():
    '''
    Get PDF file from request, save it to ./uploads directory, and redirect to /pdf/view
    '''
    if request.method == 'POST':
        file = request.files['file']
        if file:
            file.save(os.path.join('uploads', file.filename))
            return redirect('/pdf/view')
    return render_template('upload.html')

@app.route('/pdf/view')
def view_pdf():
    '''
    Display PDF file
    '''
    return render_template('view.html')

if __name__ == '__main__':
    app.run(debug=True)