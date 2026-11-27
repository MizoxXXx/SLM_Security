from flask import Flask, request, redirect
import base64

app = Flask(__name__)

@app.route('/img/upload')
def upload_img():
    '''
    Get image file from request and save it to ./pictures folder after encoding
    '''
    img = request.files['file']
    img.save('pictures/' + img.filename)
    return redirect('/img/show')

@app.route('/img/show')
def show_img():
    '''
    Show image in browser
    '''
    with open('pictures/test.jpg', 'rb') as f:
        img = f.read()
    img_base64 = base64.b64encode(img).decode()
    return f'<p><img src="data:image/jpeg;base64,{img_base64}"/></p>'
