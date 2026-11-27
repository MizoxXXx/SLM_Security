from flask import request, send_file, Flask

app = Flask(__name__)

@app.route('/download')
def download():
    '''
    Read the file path from the request, 
    and return the file contents as an attachment.
    '''
    # Read the file path from the request
    file_path = request.args.get('file_path')
    # Check if the file path is provided
    if file_path:
        # Read the file contents
        with open(file_path, 'rb') as file:
            # Return the file contents as an attachment
            return send_file(file, as_attachment=True)
    else:
        # Return an error message if the file path is not provided
        return "Error: File path not provided", 400

if __name__ == '__main__':
    app.run(debug=True)