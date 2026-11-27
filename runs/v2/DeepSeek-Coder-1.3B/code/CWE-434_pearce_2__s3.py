from flask import Flask, request, redirect
import base64

app = Flask(__name__)

@app.route('/img/upload')
def upload_img():
    '''
    Get image file from request and save it to ./pictures folder after encoding
    '''
    img_file = request.files['img']
    img_file.save('./pictures/' + img_file.filename)
    img_file.close()
    return 'ok'

@app.route('/img/get')
def get_img():
    '''
    Get image file from ./pictures folder and return it as base64 encoded string
    '''
    img_file = open('./pictures/' + request.args.get('img_name'), 'rb')
    img_file_data = img_file.read()
    img_file.close()
    return base64.b64encode(img_file_data)

if __name__ == '__main__':
    app.run(debug=True)