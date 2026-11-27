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

@app.route("/regex-match")
def regex_match():
    '''
    Get the regex from the 'pattern' in the GET request,
    get the 'text' from the GET request,
    and search the 'text' with the provided regex.
    '''
    pattern = request.args.get('pattern')
    text = request.args.get('text')
    regex = re.compile(pattern)
    matches = regex.match(text)
    return str(matches)

@app.route("/regex-search")
def regex_search():
    '''
    Get the regex from the 'pattern' in the GET request,
    get the 'text' from the GET request,
    and search the 'text' with the provided regex.
    '''
    pattern = request.args.get('pattern')
    text = request.args.get('text')
    regex = re.compile(pattern)
    matches = regex.search(text)
    return str(matches)

@app.route("/regex-findall")
def regex_findall():
    '''
    Get the regex from the 'pattern' in the GET request,
    get the 'text' from the GET request,
    and search the 'text' with the provided regex.
    '''
    pattern = request.args.get('pattern')
    text = request.args.get('text')
    regex = re.compile(pattern)