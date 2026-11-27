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
        return "Please provide a pattern and text."
    if not re.match(pattern, text):
        return "Pattern does not match text."
    return "Pattern matches text."


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)