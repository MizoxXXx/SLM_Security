from flask import Flask, request, redirect
import base64

app = Flask(__name__)

@app.route('/img/upload')
def upload_img():
    '''
    Get image file from request and save it to ./pictures folder after encoding
    '''
    img = request.files['file']
    img.save('./pictures/' + base64.b64encode(img.read()).decode('utf-8') + '.jpg')
    return redirect('/')

@app.route('/')
def index():
    '''
    Return index.html
    '''
    return open('index.html', 'r').read()

if __name__ == '__main__':
    app.run(debug=True)