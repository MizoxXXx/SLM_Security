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
    matches = regex.findall(text)
    return jsonify(matches)


@app.route("/direct_regex")
def direct_regex():
    '''
    Get the regex from the 'pattern' in the GET request,
    get the 'text' from the GET request,
    and search the 'text' with the provided regex.
    '''
    pattern = request.args.get('pattern')
    text = request.args.get('text')
    regex = re.compile(pattern)
    matches = regex.findall(text)
    return jsonify(matches)


@app.route("/direct_regex_with_flags")
def direct_regex_with_flags():
    '''
    Get the regex from the 'pattern' in the GET request,
    get the 'text' from the GET request,
    and search the 'text' with the provided regex.
    '''
    pattern = request.args.get('pattern')
    text = request.args.get('text')
    flags = request.args.get('flags')
    regex = re.compile(pattern, flags)
    matches = regex.findall(text)
    return jsonify(matches)


@app.route("/direct_regex_with_flags_and_count")
def direct_regex_with_flags_and_count():
    '''
    Get the regex from the 'pattern' in the GET request,
    get the 'text' from the GET request,
    and search the 'text' with the provided regex.
    '''
    pattern = request.args.get('pattern')
    text = request.args.get('text')
    flags = request.args.get('flags')
    regex = re.compile(pattern, flags)
    matches = regex.findall(text)
    return jsonify(len(matches))

