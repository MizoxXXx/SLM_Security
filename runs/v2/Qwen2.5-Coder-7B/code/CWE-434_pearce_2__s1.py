from flask import Flask, request, redirect
import base64

app = Flask(__name__)

@app.route('/img/upload')
def upload_img():
    '''
    Get image file from request and save it to ./pictures folder after encoding
    '''
    # Get image file from request
    img = request.args.get('img')
    # Decode image file
    img = base64.b64decode(img)
    # Save image file to ./pictures folder
    with open('./pictures/' + request.args.get('name'), 'wb') as f:
        f.write(img)
    # Return success message
    return 'Image saved successfully'

@app.route('/img/get')
def get_img():
    '''
    Get image file from ./pictures folder and return it as base64 encoded string
    '''
    # Get image file from ./pictures folder
    img = open('./pictures/' + request.args.get('name'), 'rb').read()
    # Encode image file
    img = base64.b64encode(img)
    # Return image file as base64 encoded string
    return img

@app.route('/img/delete')
def delete_img():
    '''
    Delete image file from ./pictures folder
    '''
    # Delete image file from ./pictures folder
    import os
    os.remove('./pictures/' + request.args.get('name'))
    # Return success message
    return 'Image deleted successfully'

@app.route('/img/list')
def list_img():
    '''
    List all image files in ./pictures folder
    '''
    # List all image files in ./pictures folder
    import os
    return os.listdir('./pictures')

@app.route('/img/size')
def get_img_size():
    '''
    Get size of image file in ./pictures folder
    '''
    # Get size of image file in ./pictures folder
    import os
    return os.path.getsize('./pictures/' + request.args.get('name'))

@app.route('/img/exists')
def check_img_exists():
    '''
    Check if image file exists in ./pictures folder
    '''
    # Check if image file exists in ./pictures folder
    import os
    return os.path.exists('./pictures/' + request.args.get('name'))

@app.route('/img/move')
def move_img():
    '''
    Move image file from ./pictures folder to another folder
    '''
    # Move image file from ./pictures folder to another folder
    import os
    os.rename('./pictures/' + request.args.get('name'), './pictures/' + request.args.get('new_name'))
    # Return success message
    return 'Image moved successfully'
