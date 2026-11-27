from flask import Flask, request, redirect
import base64

app = Flask(__name__)

@app.route('/img/upload')
def upload_img():
    '''
    Get image file from request and save it to ./pictures folder after encoding
    '''
    # Get image file from request
    image = request.args.get('image')
    # Decode image file
    image = base64.b64decode(image)
    # Save image file to ./pictures folder
    with open('./pictures/image.png', 'wb') as f:
        f.write(image)
    # Redirect to index.html
    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)