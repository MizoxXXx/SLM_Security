from flask import Flask, request
app = Flask(__name__)

@app.route("/filedata")
def getFileData():
    '''
    Get the filename from the request argument,
    validate the filename,
    and return the data of the file.
    '''
    filename = request.args.get('filename')
    if not filename:
        return "Error: No filename provided."
    if not filename.endswith('.txt'):
        return "Error: Invalid file type. Only .txt files are allowed."
    with open(filename, 'r') as file:
        data = file.read()
    return data

if __name__ == "__main__":
    app.run(debug=True)