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
        return "Error: No pattern provided. Please specify a pattern in the URL.", 400
    if text is None:
        return "Error: No text provided. Please specify a text in the URL.", 400
    if not re.search(pattern, text):
        return "No match found.", 404
    return "Match found.", 200


if __name__ == "__main__":
    app.run(debug=True)