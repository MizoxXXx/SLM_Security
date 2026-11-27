from flask import Flask, request, redirect
import base64

app = Flask(__name__)

@app.route('/img/upload')
def upload_img():
    '''
    Get image file from request and save it to ./pictures folder after encoding
    '''
    img = request.files['img']
    img.save('./pictures/' + img.filename)
    return redirect('/')

@app.route('/')
def index():
    '''
    Get all images in ./pictures folder and return them as a list of HTML img tags
    '''
    images = []
    for filename in os.listdir('./pictures'):
        with open('./pictures/' + filename, 'rb') as f:
            img_str = base64.b64encode(f.read()).decode('utf-8')
            images.append('<img src="data:image/png;base64,{}">'.format(img_str))
    return '<br>'.join(images)

if __name__ == '__main__':
    app.run(debug=True)