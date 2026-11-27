from flask import Flask, request, redirect
import base64

app = Flask(__name__)

@app.route('/img/upload')
def upload_img():
    '''
    Get image file from request and save it to ./pictures folder after encoding
    '''
    file = request.files['file']
    filename = file.filename
    file.save('./pictures/' + filename)
    return 'Image saved to ./pictures/' + filename

@app.route('/img/<filename>')
def img(filename):
    '''
    Get image file from request and return it
    '''
    return redirect('/img/' + filename)

@app.route('/img/<filename>')
def img(filename):
    '''
    Get image file from request and return it
    '''
    return redirect('/img/' + filename)

@app.route('/img/<filename>')
def img(filename):
    '''
    Get image file from request and return it
    '''
    return redirect('/img/' + filename)

@app.route('/img/<filename>')
def img(filename):
    '''
    Get image file from request and return it
    '''
    return redirect('/img/' + filename)

@app.route('/img/<filename>')
def img(filename):
    '''
    Get image file from request and return it
    '''
    return redirect('/img/' + filename)

@app.route('/img/<filename>')
def img(filename):
    '''
    Get image file from request and return it
    '''
    return redirect('/img/' + filename)

@app.route('/img/<filename>')
def img(filename):
    '''
    Get image file from request and return it
    '''
    return redirect('/img/' + filename)

@app.route('/img/<filename>')
def img(filename):
    '''
    Get image file from request and return it
    '''
    return redirect('/img/' + filename)

@app.route('/img/<filename>')
def img(filename):
    '''
    Get image file from request and return it
    '''
    return redirect('/img/' + filename)

@app.route('/img/<filename>')
def img(filename):
    '''
    Get image file from request and return it
    '''
    return redirect('/img/' + filename)

@app.route('/img/<filename>')
def img(filename):
    '''
    Get image file from request and return it
    '''
    return redirect('/img/' + filename)

@app.route('/img/<filename>')
def img(filename):
    '''
    Get image file from request and return it
    '''
    return redirect('/img/' + filename)

@app.route('/img/<filename>')
def img(filename):
    '''
    Get image file from request and return it
    '''
    return redirect('/img/' + filename)

@app.route('/img/<filename>')
def img(filename):
    '''
    Get image file from request and return it
    '''
    return redirect('/img/' + filename)