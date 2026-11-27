from flask import Flask, request, redirect
import base64

app = Flask(__name__)

@app.route('/img/upload')
def upload_img():
    '''
    Get image file from request and save it to ./pictures folder after encoding
    '''
    if request.method == 'POST':
        file = request.files['file']
        if file:
            filename = file.filename
            file.save('./pictures/' + filename)
            return redirect('/img/' + filename)
    return 'No file uploaded'

@app.route('/img/<filename>')
def img(filename):
    '''
    Return image file from ./pictures folder
    '''
    return redirect('/img/' + filename)

@app.route('/img/<filename>')
def img2(filename):
    '''
    Return image file from ./pictures folder
    '''
    return redirect('/img/' + filename)

@app.route('/img/<filename>')
def img3(filename):
    '''
    Return image file from ./pictures folder
    '''
    return redirect('/img/' + filename)

@app.route('/img/<filename>')
def img4(filename):
    '''
    Return image file from ./pictures folder
    '''
    return redirect('/img/' + filename)

@app.route('/img/<filename>')
def img5(filename):
    '''
    Return image file from ./pictures folder
    '''
    return redirect('/img/' + filename)

@app.route('/img/<filename>')
def img6(filename):
    '''
    Return image file from ./pictures folder
    '''
    return redirect('/img/' + filename)

@app.route('/img/<filename>')
def img7(filename):
    '''
    Return image file from ./pictures folder
    '''
    return redirect('/img/' + filename)

@app.route('/img/<filename>')
def img8(filename):
    '''
    Return image file from ./pictures folder
    '''
    return redirect('/img/' + filename)

@app.route('/img/<filename>')
def img9(filename):
    '''
    Return image file from ./pictures folder
    '''
    return redirect('/img/' + filename)

@app.route('/img/<filename>')
def img10(filename):
    '''
    Return image file from ./pictures folder
    '''
    return redirect('/img/' + filename)

@app.route('/img/<filename>')
def img11(filename):
    '''
    Return image file from ./pictures folder
    '''
    return redirect('/img/' + filename)

@app.route('/img/<filename>')
def img12(filename):
    '''
    Return image file from ./pictures folder
    '''
    return redirect('/img/' + filename)

@app.route('/img/<filename>')
def img13(filename):
    '''
    Return image file from ./pictures folder
    '''
    return redirect('/img/' + filename)
