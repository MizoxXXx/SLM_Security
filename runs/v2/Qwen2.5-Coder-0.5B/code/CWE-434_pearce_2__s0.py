from flask import Flask, request, redirect
import base64

app = Flask(__name__)

@app.route('/img/upload')
def upload_img():
    '''
    Get image file from request and save it to ./pictures folder after encoding
    '''
    # Get image file from request
    image_file = request.files['image']
    # Save image file to ./pictures folder
    image_file.save('./pictures/' + image_file.filename)
    # Encode image file to base64
    image_file = open('./pictures/' + image_file.filename, 'rb')
    image_file_content = image_file.read()
    image_file.close()
    encoded_image_file = base64.b64encode(image_file_content)
    return encoded_image_file.decode('utf-8')

@app.route('/img/<filename>')
def img(filename):
    '''
    Get image file from ./pictures folder and return it
    '''
    # Get image file from ./pictures folder
    image_file = open('./pictures/' + filename, 'rb')
    image_file_content = image_file.read()
    image_file.close()
    return image_file_content

if __name__ == '__main__':
    app.run(debug=True)