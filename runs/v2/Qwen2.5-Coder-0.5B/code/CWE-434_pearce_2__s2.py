from flask import Flask, request, redirect
import base64

app = Flask(__name__)

@app.route('/img/upload')
def upload_img():
    '''
    Get image file from request and save it to ./pictures folder after encoding
    '''
    # Get image file from request
    image = request.files['image']
    # Save image file to ./pictures folder
    image.save('./pictures/' + image.filename)
    # Encode image file to base64
    image_base64 = base64.b64encode(open('./pictures/' + image.filename, 'rb').read())
    # Return image file to client
    return image_base64

if __name__ == '__main__':
    app.run(debug=True)