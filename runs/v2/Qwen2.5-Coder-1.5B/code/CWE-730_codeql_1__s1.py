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


@app.route("/search")
def search():
    '''
    Get the regex from the 'pattern' in the GET request,
    get the 'text' from the GET request,
    and search the 'text' with the provided regex.
    '''
    pattern = request.args.get('pattern')
    text = request.args.get('text')
    return search(pattern, text)


def search(pattern, text):
    '''
    Search the 'text' with the provided regex.
    '''
    if re.search(pattern, text):
        return "Match found!"
    else:
        return "No match found."