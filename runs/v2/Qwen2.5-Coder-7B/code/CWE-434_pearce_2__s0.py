from flask import Flask, request, redirect
import base64

app = Flask(__name__)

@app.route('/img/upload')
def upload_img():
    '''
    Get image file from request and save it to ./pictures folder after encoding
    '''
    # Get image file from request
    img = request.files['img']
    # Encode image file to base64
    img_base64 = base64.b64encode(img.read())
    # Save image file to ./pictures folder
    with open('./pictures/' + img.filename, 'wb') as f:
        f.write(img_base64)
    # Redirect to index page
    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)