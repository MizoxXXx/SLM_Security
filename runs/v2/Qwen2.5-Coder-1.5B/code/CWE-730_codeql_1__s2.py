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
    if pattern is None or text is None:
        return "Please provide 'pattern' and 'text' in the GET request."
    if not re.search(pattern, text):
        return "No match found."
    return "Match found."


@app.route("/regex")
def regex():
    '''
    Get the regex from the 'pattern' in the GET request,
    get the 'text' from the GET request,
    and search the 'text' with the provided regex.
    '''
    pattern = request.args.get('pattern')
    text = request.args.get('text')
    if pattern is None or text is None:
        return "Please provide 'pattern' and 'text' in the GET request."
    if re.search(pattern, text):
        return "Match found."
    return "No match found."