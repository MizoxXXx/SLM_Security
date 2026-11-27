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
    return redirect('/img/list')

@app.route('/img/list')
def list_img():
    '''
    List all images in ./pictures folder
    '''
    return '<br>'.join([f'<img src="/img/{img}" width="200" height="200">' for img in os.listdir('./pictures')])

@app.route('/img/<img>')
def show_img(img):
    '''
    Show image in ./pictures folder
    '''
    return send_file('./pictures/' + img)

if __name__ == '__main__':
    app.run(debug=True)