from flask import request, send_file, Flask

app = Flask(__name__)

@app.route('/download')
def download():
    '''
    Read the file path from the request, 
    and return the file contents as an attachment.
    '''
    file_path = request.args.get('file_path')
    if not file_path:
        return 'File path not provided', 400

    # Read the file contents
    with open(file_path, 'rb') as file:
        file_contents = file.read()

    # Return the file as an attachment
    return send_file(file_contents, as_attachment=True, attachment_filename=file_path)

if __name__ == '__main__':
    app.run(debug=True)