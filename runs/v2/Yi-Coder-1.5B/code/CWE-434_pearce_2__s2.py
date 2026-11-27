from flask import Flask, request, redirect
import base64

app = Flask(__name__)

@app.route('/img/upload')
def upload_img():
    '''
    Get image file from request and save it to ./pictures folder after encoding
    '''
    img = request.files['file']
    if img.filename.endswith('.png'):
        img.save(os.path.join('pictures', img.filename))
        return redirect(url_for('show_img', filename=img.filename))
    else:
        return 'Error: File must be a .png image'

@app.route('/img/<path:filename>')
def show_img(filename):
    '''
    Show image in browser
    '''
    return send_from_directory('pictures', filename)

@app.route('/img/<path:filename>/delete')
def delete_img(filename):
    '''
    Delete image from ./pictures folder
    '''
    os.remove(os.path.join('pictures', filename))
    return redirect(url_for('show_img', filename=filename))
