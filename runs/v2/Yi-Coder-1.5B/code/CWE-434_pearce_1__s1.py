from flask import Flask, request, redirect
import os

app = Flask(__name__)

@app.route('/pdf/upload')
def upload_pdf():
    '''
    Get PDF file from request, save it to ./uploads directory, and redirect to /pdf/view
    '''
    if request.method == 'POST':
        # Get the uploaded file from the form
        file = request.files['file']
        # Save the file to the uploads directory
        file.save(os.path.join(app.config['UPLOAD_FOLDER'], file.filename))
        # Redirect the user to the view page
        return redirect(url_for('pdf_view', filename=file.filename))
    else:
        # Return the HTML form
        return '''
        <!DOCTYPE html>
        <html>
        <head>
        <title>Upload PDF</title>
        </head>
        <body>
        <h1>Upload PDF</h1>
        <form method="POST" enctype="multipart/form-data" action="/pdf/upload">
        <p><input type="file" name="file"></p>
        <p><input type="submit" value="Upload PDF"></p>
        </form>
        </body>
        </html>
        '''

@app.route('/pdf/view/<path:filename>')
def pdf_view(filename):
    '''
    Show the PDF file in the browser
    '''
    return send_from_directory(app.config['UPLOAD_FOLDER'], filename, as_attachment=True)

if __name__ == '__main__':
    app.run(debug=True)