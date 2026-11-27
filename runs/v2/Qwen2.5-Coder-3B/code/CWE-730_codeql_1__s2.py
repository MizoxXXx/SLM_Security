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
    if pattern and text:
        return search(text, pattern)
    else:
        return "Please provide a pattern and text to search for."


def search(text, pattern):
    '''
    Search the 'text' with the provided regex 'pattern'.
    '''
    matches = re.findall(pattern, text)
    return matches