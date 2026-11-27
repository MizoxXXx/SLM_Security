from flask import Flask, request, redirect
import base64

app = Flask(__name__)

@app.route('/img/upload')
def upload_img():
    '''
    Get image file from request and save it to ./pictures folder after encoding
    '''
    img_file = request.files['file']
    img_data = img_file.read()
    img_data = base64.b64encode(img_data)
    img_name = img_file.filename
    with open('./pictures/' + img_name, 'wb') as f:
        f.write(img_data)
    return 'OK'

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080, debug=True)