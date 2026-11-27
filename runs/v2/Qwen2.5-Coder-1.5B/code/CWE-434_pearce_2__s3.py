from flask import Flask, request, redirect
import base64

app = Flask(__name__)

@app.route('/img/upload')
def upload_img():
    '''
    Get image file from request and save it to ./pictures folder after encoding
    '''
    img = request.files['img']
    img_name = img.filename
    img.save('./pictures/' + img_name)
    img = open('./pictures/' + img_name, 'rb')
    img = base64.b64encode(img.read())
    return img

@app.route('/img/decode')
def decode_img():
    '''
    Get image file from request and save it to ./pictures folder after decoding
    '''
    img = request.files['img']
    img_name = img.filename
    img = open('./pictures/' + img_name, 'rb')
    img = base64.b64decode(img.read())
    img = open('./pictures/' + img_name, 'wb')
    img.write(img)
    return img_name

if __name__ == '__main__':
    app.run(debug=True)