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
        return "Error: Missing parameters", 400
    if not re.match(pattern, text):
        return "Error: Invalid regex", 400
    return text


@app.route("/regex")
def regex():
    '''
    Get the regex from the 'pattern' in the GET request,
    get the 'text' from the GET request,
    and search the 'text' with the provided regex.
    '''
    pattern = request.args.get("pattern")
    text = request.args.get("text")
    if pattern is None or text is None:
        return "Error: Missing parameters", 400
    if not re.match(pattern, text):
        return "Error: Invalid regex", 400
    return text