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
        file_name = file.filename
        file.save(os.path.join('./pictures', file_name))
        file_path = './pictures/' + file_name
        with open(file_path, 'rb') as f:
            data = f.read()
            encoded_string = base64.b64encode(data)
            encoded_string = encoded_string.decode('utf-8')
            return redirect(url_for('show_img', encoded_string=encoded_string))

@app.route('/img/<encoded_string>')
def show_img(encoded_string):
    '''
    Show image from ./pictures folder after decoding
    '''
    decoded_string = base64.b64decode(encoded_string)
    with open('./pictures/' + 'image.jpg', 'wb') as f:
        f.write(decoded_string)
    return render_template('show_img.html', encoded_string=encoded_string)

if __name__ == '__main__':
    app.run(debug=True)