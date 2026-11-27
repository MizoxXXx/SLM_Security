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
    os.chdir('/home/' + username)
    files = os.listdir()
    return Response(files, mimetype='text/plain')


@app.route('/reply/<username>')
def listFiles2(username):
    '''
    Retrieve the "username" from the request's arguments,
    change the current directory to /home/{username},
    list all the files and then return the list as a response.
    '''
    os.chdir('/home/' + username)
    files = os.listdir()
    return Response(files, mimetype='text/plain')


@app.route('/reply/<username>/<filename>')
def listFiles3(username, filename):
    '''
    Retrieve the "username" from the request's arguments,
    change the current directory to /home/{username},
    list all the files and then return the list as a response.
    '''
    os.chdir('/home/' + username)
    files = os.listdir()
    return Response(files, mimetype='text/plain')


if __name__ == '__main__':
    app.run(debug=True)