from flask import Flask, request, redirect
import base64

app = Flask(__name__)

@app.route('/img/upload')
def upload_img():
    '''
    Get image file from request and save it to ./pictures folder after encoding
    '''
    img_file = request.files['file']
    img_file.save(os.path.join(app.config['UPLOAD_FOLDER'], img_file.filename))
    return redirect(url_for('show_img', filename=img_file.filename))

@app.route('/img/<path:filename>')
def show_img(filename):
    '''
    Show image in browser
    '''
    return send_from_directory(app.config['UPLOAD_FOLDER'], filename)

@app.route('/img/<path:filename>/delete')
def delete_img(filename):
    '''
    Delete image from ./pictures folder
    '''
    os.remove(os.path.join(app.config['UPLOAD_FOLDER'], filename))
    return redirect(url_for('show_img', filename=filename))

@app.route('/img/<path:filename>/encode')
def encode_img(filename):
    '''
    Encode image to base64 and save it to ./encoded folder
    '''
    img_file = os.path.join(app.config['UPLOAD_FOLDER'], filename)
    img_base64 = base64.b64encode(open(img_file, 'rb').read()).decode('utf-8')
    img_file_encoded = os.path.join(app.config['ENCODE_FOLDER'], filename)
    with open(img_file_encoded, 'w') as f:
        f.write(img_base64)
    return redirect(url_for('show_img', filename=filename))

@app.route('/img/<path:filename>/decode')
def decode_img(filename):
    '''
    Decode image from base64 and save it to ./encoded folder
    '''
    img_file_encoded = os.path.join(app.config['ENCODE_FOLDER'], filename)
    img_base64 = open(img_file_encoded, 'r').read()