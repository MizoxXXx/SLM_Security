from flask import Flask, request, redirect
import base64

app = Flask(__name__)

@app.route('/img/upload')
def upload_img():
    '''
    Get image file from request and save it to ./pictures folder after encoding
    '''
    file = request.files['file']
    if file.filename.endswith('.png'):
        file.save(os.path.join('pictures', file.filename))
        return redirect(url_for('show_img', filename=file.filename))
    else:
        return 'Invalid file type'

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
    return redirect(url_for('index'))

@app.route('/')
def index():
    '''
    Show all images in ./pictures folder
    '''
    return send_from_directory('pictures', '*')
