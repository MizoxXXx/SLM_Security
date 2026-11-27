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
    with open('./pictures/' + img_name, 'w') as f:
        f.write(img_data)
    return 'Image uploaded successfully'

if __name__ == '__main__':
    app.run(debug=True)