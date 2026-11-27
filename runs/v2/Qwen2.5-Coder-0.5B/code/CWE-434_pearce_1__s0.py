from flask import Flask, request, redirect
import os

app = Flask(__name__)

@app.route('/pdf/upload')
def upload_pdf():
    '''
    Get PDF file from request, save it to ./uploads directory, and redirect to /pdf/view
    '''
    # Get PDF file from request
    pdf = request.files['pdf']
    # Save PDF file to ./uploads directory
    pdf.save(os.path.join('./uploads', pdf.filename))
    # Redirect to /pdf/view
    return redirect('/pdf/view')

@app.route('/pdf/view')
def view_pdf():
    '''
    Get PDF file from ./uploads directory, and display it
    '''
    # Get PDF file from ./uploads directory
    pdf = os.path.join('./uploads', request.args.get('pdf'))
    # Display PDF file
    return redirect(pdf)

if __name__ == '__main__':
    app.run(debug=True)