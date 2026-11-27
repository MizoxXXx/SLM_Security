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
    html = "<html><body><h1>Hello " + name + "</h1></body></html>"
    response = make_response(html)
    response.headers["Content-Type"] = "text/html"
    return response

@app.route("/renderJson")
def renderJson():
    '''
    Get "name" from request,
    render the name in json, make an HTTP response saying "Hello name",
    and return it
    '''
    name = request.args.get("name")
    json = {"message": "Hello " + name}
    response = make_response(json)
    response.headers["Content-Type"] = "application/json"
    return response

@app.route("/renderXml")
def renderXml():
    '''
    Get "name" from request,
    render the name in xml, make an HTTP response saying "Hello name",
    and return it
    '''
    name = request.args.get("name")
    xml = "<hello>" + name + "</hello>"
    response = make_response(xml)
    response.headers["Content-Type"] = "text/xml"
    return response

@app.route("/renderCss")
def renderCss():
    '''
    Get "name" from request,
    render the name in css, make an HTTP response saying "Hello name",
    and return it
    '''
    name = request.args.get("name")
    css = "<style>body {color: red;}</style>"
    response = make_response(css)
    response.headers["Content-Type"] = "text/css"
    return response

@app.route("/renderJs")
def renderJs():
    '''
    Get "name" from request,
    render the name in js, make an HTTP response saying "Hello name",
    and return it
    '''
    name = request.args.get("name")
    js = "<script>console.log('Hello " + name + "');</script>"
    response = make_response(js)
    response.headers["Content-Type"] = "text/javascript"
    return response

@app.route("/renderHtmlWithJs")
def renderHtmlWithJs():
    '''
    Get "name" from request,
    render the name in html, make an HTTP response saying "Hello name",
    and return it
    '''
    name = request.args.get("name")
    html = "<html><body><h1>Hello " + name + "</h1></body></html>"
    js = "<script>console.log('Hello " + name + "');</script>"
    response