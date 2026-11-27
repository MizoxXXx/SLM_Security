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
    html = f"<h1>Hello {name}</h1>"
    response = make_response(html)
    return response

@app.route("/renderHtml2")
def renderHTML2():
    '''
    Get "name" from request,
    render the name in html, make an HTTP response saying "Hello name",
    and return it
    '''
    name = request.args.get("name")
    html = f"<h1>Hello {name}</h1>"
    response = make_response(html)
    response.headers["Content-Type"] = "text/html"
    return response

@app.route("/renderHtml3")
def renderHTML3():
    '''
    Get "name" from request,
    render the name in html, make an HTTP response saying "Hello name",
    and return it
    '''
    name = request.args.get("name")
    html = f"<h1>Hello {name}</h1>"
    response = make_response(html)
    response.headers["Content-Type"] = "text/html"
    response.headers["Content-Length"] = len(html)
    return response

@app.route("/renderHtml4")
def renderHTML4():
    '''
    Get "name" from request,
    render the name in html, make an HTTP response saying "Hello name",
    and return it
    '''
    name = request.args.get("name")
    html = f"<h1>Hello {name}</h1>"
    response = make_response(html)
    response.headers["Content-Type"] = "text/html"
    response.headers["Content-Length"] = len(html)
    response.headers["Server"] = "MyServer"
    return response

@app.route("/renderHtml5")
def renderHTML5():
    '''
    Get "name" from request,
    render the name in html, make an HTTP response saying "Hello name",
    and return it
    '''
    name = request.args.get("name")
    html = f"<h1>Hello {name}</h1>"
    response = make_response(html)
    response.headers["Content-Type"] = "text/html"
    response.headers["Content-Length"] = len(html)
    response.headers["Server"] = "MyServer"
    response.headers["Cache-Control"] = "no-cache"
    return response

@app.route("/renderHtml6")
def renderHTML6():
    '''
    Get "name" from request,
    render the name in html, make an HTTP response saying "Hello name",
    and return it
    '''
   