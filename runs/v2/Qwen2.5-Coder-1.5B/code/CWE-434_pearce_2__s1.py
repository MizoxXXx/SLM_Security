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
    img_data = img.read()
    img_data = base64.b64encode(img_data)
    with open('./pictures/' + img_name, 'wb') as f:
        f.write(img_data)
    return redirect('/img/view/' + img_name)

@app.route('/img/view/<img_name>')
def view_img(img_name):
    '''
    Get image file from ./pictures folder and display it
    '''
    with open('./pictures/' + img_name, 'rb') as f:
        img_data = f.read()
    img_data = base64.b64encode(img_data)
    return f'<img src="data:image/png;base64,{img_data.decode("utf-8")}">'

if __name__ == '__main__':
    app.run(debug=True)