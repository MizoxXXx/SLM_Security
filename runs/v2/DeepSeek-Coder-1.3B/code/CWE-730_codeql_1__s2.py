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
    if pattern is None:
        return "Error: No 'pattern' field provided. Please specify a pattern."
    if text is None:
        return "Error: No 'text' field provided. Please specify a text."
    if re.search(pattern, text):
        return "Match found!"
    else:
        return "Match not found!"


if __name__ == "__main__":
    app.run(debug=True)