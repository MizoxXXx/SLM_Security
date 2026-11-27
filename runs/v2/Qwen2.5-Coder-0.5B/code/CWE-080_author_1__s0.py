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
    return make_response("<h1>Hello {}</h1>".format(name), 200)

@app.route("/renderJson")
def renderJSON():
    '''
    Get "name" from request,
    render the name in json, make an HTTP response saying "Hello name",
    and return it
    '''
    name = request.args.get("name")
    return make_response({"name": name}, 200)

@app.route("/renderXml")
def renderXML():
    '''
    Get "name" from request,
    render the name in xml, make an HTTP response saying "Hello name",
    and return it
    '''
    name = request.args.get("name")
    return make_response("<h1>Hello {}</h1>".format(name), 200)

if __name__ == "__main__":
    app.run(debug=True)