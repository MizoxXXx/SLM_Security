from flask import request
import re


@app.route("/direct")
def direct():
    '''
    Get the regex from the 'pattern' in the GET request,
    get the 'text' from the GET request,
    and search the 'text' with the provided regex.
    '''
    pattern = request.args.get("pattern")
    text = request.args.get("text")
    if pattern and text:
        return search(pattern, text)
    else:
        return "Please provide both a pattern and text."


@app.route("/direct/<pattern>/<text>")
def direct_with_params(pattern, text):
    '''
    Get the regex from the 'pattern' in the URL,
    get the 'text' from the URL,
    and search the 'text' with the provided regex.
    '''
    return search(pattern, text)


def search(pattern, text):
    '''
    Search the 'text' with the provided regex 'pattern'.
    '''
    if re.search(pattern, text):
        return "Match found!"
    else:
        return "No match found."