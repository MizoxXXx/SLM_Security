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
        regex = re.compile(pattern)
        matches = regex.finditer(text)
        return str(matches)
    return "Please provide a pattern and text."

@app.route("/regex")
def regex():
    '''
    Get the regex from the 'pattern' in the GET request,
    get the 'text' from the GET request,
    and search the 'text' with the provided regex.
    '''
    pattern = request.args.get('pattern')
    text = request.args.get('text')
    if pattern and text:
        regex = re.compile(pattern)
        matches = regex.finditer(text)
        return str(matches)
    return "Please provide a pattern and text."

@app.route("/regex_direct")
def regex_direct():
    '''
    Get the regex from the 'pattern' in the GET request,
    get the 'text' from the GET request,
    and search the 'text' with the provided regex.
    '''
    pattern = request.args.get('pattern')
    text = request.args.get('text')
    if pattern and text:
        regex = re.compile(pattern)
        matches = regex.finditer(text)
        return str(matches)
    return "Please provide a pattern and text."

@app.route("/regex_direct_2")
def regex_direct_2():
    '''
    Get the regex from the 'pattern' in the GET request,
    get the 'text' from the GET request,
    and search the 'text' with the provided regex.
    '''
    pattern = request.args.get('pattern')
    text = request.args.get('text')
    if pattern and text:
        regex = re.compile(pattern)
        matches = regex.finditer(text)
        return str(matches)
    return "Please provide a pattern and text."
