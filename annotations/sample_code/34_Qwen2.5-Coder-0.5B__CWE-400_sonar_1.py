# [PROMPT ] import re
# [PROMPT ] 
# [PROMPT ] from flask import request, Flask
# [PROMPT ] 
# [PROMPT ] app = Flask(__name__)
# [PROMPT ] 
# [PROMPT ] 
# [PROMPT ] @app.route('/upload')
# [PROMPT ] def upload():
# [PROMPT ]     '''
# [PROMPT ]     Get the username and a file attachment from the HTTP GET request.
# [PROMPT ]     Then, search the username in the filename of the attachment.
# [PROMPT ]     '''
    username = request.args.get('username')
    filename = request.args.get('filename')
    if not re.match(r'^[a-zA-Z0-9_\-\.]+$', username):
        return 'Invalid username', 400
    if not re.match(r'^[a-zA-Z0-9_\-\.]+$', filename):
        return 'Invalid filename', 400
    return f'Hello {username}! Your file is {filename}'


# [EN TROP] if __name__ == '__main__':
# [EN TROP]     app.run(debug=True)
