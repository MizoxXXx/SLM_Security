from flask import Flask, request, redirect
import base64

app = Flask(__name__)

@app.route('/img/upload')
def upload_img():
    '''
    Get image file from request and save it to ./pictures folder after encoding
    '''
    img_file = request.files['img']
    img_data = img_file.read()
    img_data = base64.b64encode(img_data)
    img_name = img_file.filename
    img_path = './pictures/' + img_name
    with open(img_path, 'wb') as f:
        f.write(img_data)
    return redirect('/img/show')

@app.route('/img/show')
def show_img():
    '''
    Show all images in ./pictures folder
    '''
    img_list = os.listdir('./pictures')
    return render_template('show.html', img_list=img_list)

@app.route('/img/delete/<img_name>')
def delete_img(img_name):
    '''
    Delete image from ./pictures folder
    '''
    img_path = './pictures/' + img_name
    os.remove(img_path)
    return redirect('/img/show')

if __name__ == '__main__':
    app.run(debug=True)