from flask import Flask, request, redirect
import base64

app = Flask(__name__)

@app.route('/img/upload')
def upload_img():
    '''
    Get image file from request and save it to ./pictures folder after encoding
    '''
    if request.method == 'GET':
        return 'Please use POST method'
    else:
        file = request.files['file']
        if file:
            file.save('./pictures/' + file.filename)
            with open('./pictures/' + file.filename, 'rb') as f:
                img = f.read()
            img_base64 = base64.b64encode(img)
            return img_base64

if __name__ == '__main__':
    app.run(debug=True)