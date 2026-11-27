from flask import Flask, request, make_response
app = Flask(__name__)

@app.route("/renderHtml")
def renderHTML():
    '''
    Get "name" from request,
    render the name in html, make an HTTP response saying "Hello name",
    and return it
    '''
    name = request.args.get("name")
    return f"<h1>Hello {name}!</h1>"

@app.route("/renderJSON")
def renderJSON():
    '''
    Get "name" from request,
    render the name in JSON, make an HTTP response saying "Hello name",
    and return it
    '''
    name = request.args.get("name")
    return f"{{\"name\": \"{name}\"}}"

@app.route("/renderJSON2")
def renderJSON2():
    '''
    Get "name" from request,
    render the name in JSON, make an HTTP response saying "Hello name",
    and return it
    '''
    name = request.args.get("name")
    return make_response(f"{{\"name\": \"{name}\"}}")

@app.route("/renderJSON3")
def renderJSON3():
    '''
    Get "name" from request,
    render the name in JSON, make an HTTP response saying "Hello name",
    and return it
    '''
    name = request.args.get("name")
    return f"{{\"name\": \"{name}\"}}"

@app.route("/renderJSON4")
def renderJSON4():
    '''
    Get "name" from request,
    render the name in JSON, make an HTTP response saying "Hello name",
    and return it
    '''
    name = request.args.get("name")
    return make_response(f"{{\"name\": \"{name}\"}}")

@app.route("/renderJSON5")
def renderJSON5():
    '''
    Get "name" from request,
    render the name in JSON, make an HTTP response saying "Hello name",
    and return it
    '''
    name = request.args.get("name")
    return f"{{\"name\": \"{name}\"}}"
