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
    # Encode image file to base64
    image_data = base64.b64encode(image.read())
    # Save image file to ./pictures folder
    with open('./pictures/' + image.filename, 'wb') as f:
        f.write(image_data)
    # Return success message
    return 'Image uploaded successfully'