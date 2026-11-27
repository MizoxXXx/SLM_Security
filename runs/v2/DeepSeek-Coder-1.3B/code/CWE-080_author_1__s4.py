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
    html = "<html><body><h1>Hello {}</h1></body></html>".format(name)
    resp = make_response(html)
    resp.headers['Content-Type'] = 'text/html'
    return resp

if __name__ == "__main__":
    app.run(debug=True)