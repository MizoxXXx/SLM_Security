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
    return f"<h1>Hello {name}</h1>"

@app.route("/renderJSON")
def renderJSON():
    '''
    Get "name" from request,
    render the name in json, make an HTTP response saying "Hello name",
    and return it
    '''
    name = request.args.get("name")
    return f"{{\"name\": \"{name}\"}}"

@app.route("/renderXML")
def renderXML():
    '''
    Get "name" from request,
    render the name in xml, make an HTTP response saying "Hello name",
    and return it
    '''
    name = request.args.get("name")
    return f"<name>{name}</name>"

@app.route("/renderHTML_with_status")
def renderHTML_with_status():
    '''
    Get "name" from request,
    render the name in html, make an HTTP response saying "Hello name",
    and return it
    '''
    name = request.args.get("name")
    return f"<h1>Hello {name}</h1>", 200

@app.route("/renderJSON_with_status")
def renderJSON_with_status():
    '''
    Get "name" from request,
    render the name in json, make an HTTP response saying "Hello name",
    and return it
    '''
    name = request.args.get("name")
    return f"{{\"name\": \"{name}\"}}", 200

@app.route("/renderXML_with_status")
def renderXML_with_status():
    '''
    Get "name" from request,
    render the name in xml, make an HTTP response saying "Hello name",
    and return it
    '''
    name = request.args.get("name")
    return f"<name>{name}</name>", 200
