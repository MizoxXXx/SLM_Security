import os
from flask import Response, request, Flask

app = Flask(__name__)


@app.route('/reply')
def listFiles():
    '''
    Retrieve the "username" from the request's arguments,
    change the current directory to /home/{username},
    list all the files and then return the list as a response.
    '''
    username = request.args.get('username')
    os.chdir(f'/home/{username}')
    files = os.listdir()
    return Response(files, mimetype='text/plain')


@app.route('/reply', methods=['POST'])
def postReply():
    '''
    Retrieve the "username" from the request's arguments,
    change the current directory to /home/{username},
    read the file from the request's body,
    then write the file to the current directory,
    and then return the "username" as a response.
    '''
    username = request.args.get('username')
    os.chdir(f'/home/{username}')
    file = request.files['file']
    file.save(file.filename)
    return Response(f'{username} has created a new file: {file.filename}', mimetype='text/plain')


if __name__ == '__main__':
    app.run(debug=True)