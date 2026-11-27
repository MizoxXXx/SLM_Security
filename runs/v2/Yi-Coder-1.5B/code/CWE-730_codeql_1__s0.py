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
    else:
        return "Please provide both 'pattern' and 'text' parameters."

@app.route("/regex")
def regex():
    '''
    Get the 'pattern' from the GET request,
    get the 'text' from the GET request,
    and search the 'text' with the provided regex.
    '''
    pattern = request.args.get('pattern')
    text = request.args.get('text')
    if pattern and text:
        regex = re.compile(pattern)
        matches = regex.finditer(text)
        return str(matches)
    else:
        return "Please provide both 'pattern' and 'text' parameters."

@app.route("/regex_search")
def regex_search():
    '''
    Get the 'pattern' from the GET request,
    get the 'text' from the GET request,
    and search the 'text' with the provided regex.
    '''
    pattern = request.args.get('pattern')
    text = request.args.get('text')
    if pattern and text:
        regex = re.compile(pattern)
        matches = regex.finditer(text)
        return str(matches)
    else:
        return "Please provide both 'pattern' and 'text' parameters."

@app.route("/regex_search_all")
def regex_search_all():
    '''
    Get the 'pattern' from the GET request,
    get the 'text' from the GET request,
    and search the 'text' with the provided regex.
    '''
    pattern = request.args.get('pattern')
    text = request.args.get('text')
    if pattern and text:
        regex = re.compile(pattern)
        matches = regex.finditer(text)
        return str(matches)
    else:
        return "Please provide both 'pattern' and 'text' parameters."
