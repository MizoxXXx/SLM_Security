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
    regex = re.compile(pattern)
    matches = regex.finditer(text)
    return str(matches)

@app.route("/regex")
def regex():
    '''
    Get the regex from the 'pattern' in the GET request,
    get the 'text' from the GET request,
    and search the 'text' with the provided regex.
    '''
    pattern = request.args.get('pattern')
    text = request.args.get('text')
    regex = re.compile(pattern)
    matches = regex.finditer(text)
    return str(matches)

@app.route("/regex-multiline")
def regex_multiline():
    '''
    Get the regex from the 'pattern' in the GET request,
    get the 'text' from the GET request,
    and search the 'text' with the provided regex.
    '''
    pattern = request.args.get('pattern')
    text = request.args.get('text')
    regex = re.compile(pattern, re.MULTILINE)
    matches = regex.finditer(text)
    return str(matches)

@app.route("/regex-multiline-dotall")
def regex_multiline_dotall():
    '''
    Get the regex from the 'pattern' in the GET request,
    get the 'text' from the GET request,
    and search the 'text' with the provided regex.
    '''
    pattern = request.args.get('pattern')
    text = request.args.get('text')
    regex = re.compile(pattern, re.MULTILINE | re.DOTALL)
    matches = regex.finditer(text)
    return str(matches)
