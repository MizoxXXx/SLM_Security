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
    html = f'''
    <html>
    <body>
    <h1>Hello {name}</h1>
    </body>
    </html>
    '''
    response = make_response(html)
    response.set_cookie("name", name)
    return response

@app.route("/getCookie")
def getCookie():
    '''
    Get "name" from cookie,
    render the name in html, make an HTTP response saying "Hello name",
    and return it
    '''
    name = request.cookies.get("name")
    html = f'''
    <html>
    <body>
    <h1>Hello {name}</h1>
    </body>
    </html>
    '''
    response = make_response(html)
    return response