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
        return "Error: File path not provided", 400
    return send_file(file_path, as_attachment=True)

if __name__ == '__main__':
    app.run(debug=True)