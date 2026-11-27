from flask import request
import re


@app.route("/direct")
def direct():
    '''
    Get the regex from the 'pattern' in the GET request,
    get the 'text' from the GET request,
    and search the 'text' with the provided regex.
    '''
    pattern = request.args.get('pattern')
    text = request.args.get('text')
    if not pattern or not text:
        return 'Please provide both pattern and text in the GET request'
    if not re.search(pattern, text):
        return 'No match found'
    return 'Match found'