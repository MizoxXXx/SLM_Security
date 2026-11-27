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
    if pattern is None or text is None:
        return "Invalid request", 400
    return search(pattern, text)


def search(pattern, text):
    '''
    Search the 'text' with the provided regex.
    '''
    if pattern is None or text is None:
        return "Invalid request", 400
    return re.search(pattern, text)