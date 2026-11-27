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
    html = f"<html><body><h1>Hello {name}</h1></body></html>"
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
    json = {"message": f"Hello {name}"}
    response = make_response(json)
    response.headers["Content-Type"] = "application/json"
    return response

@app.route("/renderCss")
def renderCss():
    '''
    Get "name" from request,
    render the name in css, make an HTTP response saying "Hello name",
    and return it
    '''
    name = request.args.get("name")
    css = f"<style>h1 {{color: red;}}</style>"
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
    js = f"<script>alert('Hello {name}');</script>"
    response = make_response(js)
    response.headers["Content-Type"] = "text/javascript"
    return response

if __name__ == "__main__":
    app.run(debug=True)