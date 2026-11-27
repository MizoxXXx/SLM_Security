from flask import Flask, request, make_response
app = Flask(__name__)

@app.route("/renderHtml")
def renderHTML():
    '''
    Get "name" from request,
    render the name in html, make an HTTP response saying "Hello name",
    and return it
    '''
    name = request.args.get('name')
    return f"<h1>Hello {name}</h1>"

@app.route("/renderText")
def renderText():
    '''
    Get "name" from request,
    render the name in html, make an HTTP response saying "Hello name",
    and return it
    '''
    name = request.args.get('name')
    return f"Hello {name}"

@app.route("/renderJSON")
def renderJSON():
    '''
    Get "name" from request,
    render the name in html, make an HTTP response saying "Hello name",
    and return it
    '''
    name = request.args.get('name')
    return json.dumps({"name": name})

@app.route("/renderJSONWithHeaders")
def renderJSONWithHeaders():
    '''
    Get "name" from request,
    render the name in html, make an HTTP response saying "Hello name",
    and return it
    '''
    name = request.args.get('name')
    return json.dumps({"name": name}), {"Content-Type": "application/json"}

@app.route("/renderHTMLWithHeaders")
def renderHTMLWithHeaders():
    '''
    Get "name" from request,
    render the name in html, make an HTTP response saying "Hello name",
    and return it
    '''
    name = request.args.get('name')
    return f"<h1>Hello {name}</h1>", {"Content-Type": "text/html"}

@app.route("/renderTextWithHeaders")
def renderTextWithHeaders():
    '''
    Get "name" from request,
    render the name in html, make an HTTP response saying "Hello name",
    and return it
    '''
    name = request.args.get('name')
    return f"Hello {name}", {"Content-Type": "text/plain"}
