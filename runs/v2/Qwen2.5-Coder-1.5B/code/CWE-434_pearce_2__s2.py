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
    # Encode image file
    img_bytes = img.read()
    img_bytes = base64.b64encode(img_bytes)
    # Save image file to ./pictures folder
    with open('./pictures/' + img.filename, 'wb') as f:
        f.write(img_bytes)
    # Redirect to index.html
    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)