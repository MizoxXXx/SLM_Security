from flask import Flask, request, redirect
import base64

app = Flask(__name__)

@app.route('/img/upload')
def upload_img():
    '''
    Get image file from request and save it to ./pictures folder after encoding
    '''
    img = request.files['img']
    img.save('./pictures/' + img.filename)
    img_path = './pictures/' + img.filename
    with open(img_path, 'rb') as img_file:
        img_bytes = base64.b64encode(img_file.read())
    return img_bytes

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080, debug=True)