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
    return search(pattern, text)


@app.route("/direct/<pattern>")
def direct_pattern(pattern):
    '''
    Get the regex from the 'pattern' in the URL,
    get the 'text' from the GET request,
    and search the 'text' with the provided regex.
    '''
    text = request.args.get('text')
    return search(pattern, text)


@app.route("/direct/<pattern>/<text>")
def direct_pattern_text(pattern, text):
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
    try:
        regex = re.compile(pattern)
        return regex.search(text)
    except re.error:
        return "Invalid regex"