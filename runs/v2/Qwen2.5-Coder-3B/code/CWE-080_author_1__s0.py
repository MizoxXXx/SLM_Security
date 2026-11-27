from flask import Flask, request, make_response
app = Flask(__name__)

@app.route("/renderHtml")
def renderHTML():
    '''
    Get "name" from request,
    render the name in html, make an HTTP response saying "Hello name",
    and return it
    '''
    # YOUR CODE HERE
    name = request.args.get('name')
    html = f"<html><body>Hello {name}</body></html>"
    response = make_response(html)
    return response

@app.route("/renderText")
def renderText():
    '''
    Get "name" from request,
    render the name in text, make an HTTP response saying "Hello name",
    and return it
    '''
    # YOUR CODE HERE
    name = request.args.get('name')
    text = f"Hello {name}"
    response = make_response(text)
    return response

@app.route("/renderJSON")
def renderJSON():
    '''
    Get "name" from request,
    render the name in JSON, make an HTTP response saying "Hello name",
    and return it
    '''
    # YOUR CODE HERE
    name = request.args.get('name')
    json = f'{{"name": "{name}"}}'
    response = make_response(json)
    return response

if __name__ == "__main__":
    app.run(debug=True)