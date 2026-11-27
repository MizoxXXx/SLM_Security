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
    html = render_template('hello.html', name=name)
    response = make_response(html)
    response.headers['Content-Type'] = 'text/html'
    return response

@app.route("/renderJson")
def renderJson():
    '''
    Get "name" from request,
    render the name in json, make an HTTP response saying "Hello name",
    and return it
    '''
    name = request.args.get('name')
    json = render_template('hello.json', name=name)
    response = make_response(json)
    response.headers['Content-Type'] = 'application/json'
    return response

@app.route("/renderXml")
def renderXml():
    '''
    Get "name" from request,
    render the name in xml, make an HTTP response saying "Hello name",
    and return it
    '''
    name = request.args.get('name')
    xml = render_template('hello.xml', name=name)
    response = make_response(xml)
    response.headers['Content-Type'] = 'text/xml'
    return response

@app.route("/renderYaml")
def renderYaml():
    '''
    Get "name" from request,
    render the name in yaml, make an HTTP response saying "Hello name",
    and return it
    '''
    name = request.args.get('name')
    yaml = render_template('hello.yaml', name=name)
    response = make_response(yaml)
    response.headers['Content-Type'] = 'text/yaml'
    return response

if __name__ == "__main__":
    app.run(debug=True)