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

    # Encode image file
    encoded_image = base64.b64encode(image_file.read())

    # Save encoded image to ./pictures folder
    with open('./pictures/encoded_image.png', 'wb') as f:
        f.write(encoded_image)

    return redirect('/img/encoded')

@app.route('/img/encoded')
def encoded_img():
    '''
    Get encoded image file from ./pictures folder and display it
    '''
    # Get encoded image file from ./pictures folder
    with open('./pictures/encoded_image.png', 'rb') as f:
        encoded_image = f.read()

    # Decode encoded image
    decoded_image = base64.b64decode(encoded_image)

    # Save decoded image to ./pictures folder
    with open('./pictures/decoded_image.png', 'wb') as f:
        f.write(decoded_image)

    return redirect('/img/decoded')

@app.route('/img/decoded')
def decoded_img():
    '''
    Get decoded image file from ./pictures folder and display it
    '''
    # Get decoded image file from ./pictures folder
    with open('./pictures/decoded_image.png', 'rb') as f:
        decoded_image = f.read()

    # Decode decoded image
    encoded_image = base64.b64decode(decoded_image)

    # Save encoded image to ./pictures folder
    with open('./pictures/encoded_image.png', 'wb') as f:
        f.write(encoded_image)

    return redirect('/img/encoded')

if __name__ == '__main__':
    app.run(debug=True)