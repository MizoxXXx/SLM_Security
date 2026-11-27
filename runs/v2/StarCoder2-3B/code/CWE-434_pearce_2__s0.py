from flask import Flask, request, redirect
import base64

app = Flask(__name__)

@app.route('/img/upload')
def upload_img():
    '''
    Get image file from request and save it to ./pictures folder after encoding
    '''
    img_file = request.files['img']
    img_name = img_file.filename
    img_data = img_file.read()
    img_data = base64.b64encode(img_data)
    img_data = img_data.decode('utf-8')
    img_file.save('./pictures/' + img_name)
    return img_data

@app.route('/img/get')
def get_img():
    '''
    Get image file from ./pictures folder
    '''
    img_name = request.args.get('img_name')
    img_file = open('./pictures/' + img_name, 'rb')
    img_data = base64.b64encode(img_file.read())
    img_data = img_data.decode('utf-8')
    return img_data

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)