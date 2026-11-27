from flask import Flask, request, redirect
import base64

app = Flask(__name__)

@app.route('/img/upload')
def upload_img():
    '''
    Get image file from request and save it to ./pictures folder after encoding
    '''
    if request.method == 'GET':
        return redirect(request.url)
    elif request.method == 'POST':
        file = request.files['file']
        file.save('./pictures/' + file.filename)
        with open('./pictures/' + file.filename, 'rb') as f:
            img_str = base64.b64encode(f.read())
        return img_str

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)