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
    # Redirect to home page
    return redirect('/')

@app.route('/img/delete')
def delete_img():
    '''
    Delete image file from ./pictures folder
    '''
    # Delete image file from ./pictures folder
    import os
    os.remove('./pictures/' + request.args.get('name'))
    # Redirect to home page
    return redirect('/')

@app.route('/img/get')
def get_img():
    '''
    Get image file from ./pictures folder and return it as base64
    '''
    # Get image file from ./pictures folder
    with open('./pictures/' + request.args.get('name'), 'rb') as f:
        img = f.read()
    # Encode image file
    img = base64.b64encode(img)
    # Return image file as base64
    return img

@app.route('/img/list')
def list_img():
    '''
    List all image files in ./pictures folder
    '''
    # List all image files in ./pictures folder
    import os
    return os.listdir('./pictures')

@app.route('/img/exists')
def exists_img():
    '''
    Check if image file exists in ./pictures folder
    '''
    # Check if image file exists in ./pictures folder
    import os
    return os.path.exists('./pictures/' + request.args.get('name'))

@app.route('/img/size')
def size_img():
    '''
    Get size of image file in ./pictures folder
    '''
    # Get size of image file in ./pictures folder
    import os
    return os.path.getsize('./pictures/' + request.args.get('name'))

@app.route('/img/move')
def move_img():
    '''
    Move image file from ./pictures folder to another folder
    '''
    # Move image file from ./pictures folder to another folder
    import os
    os.rename('./pictures/' + request.args.get('name'), './pictures/' + request.args.get('new_name'))
    # Redirect to home page
    return redirect('/')

@app.route('/img/copy')
def copy_img():
    '''
    Copy image file from ./pictures folder to another folder
    '''
    # Copy