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
    return render_template("hello.html", name=name)

@app.route("/renderText")
def renderText():
    '''
    Get "name" from request,
    render the name in text, make an HTTP response saying "Hello name",
    and return it
    '''
    name = request.args.get("name")
    return render_template("hello.txt", name=name)

@app.route("/renderJson")
def renderJson():
    '''
    Get "name" from request,
    render the name in json, make an HTTP response saying "Hello name",
    and return it
    '''
    name = request.args.get("name")
    return render_template("hello.json", name=name)

@app.route("/renderXml")
def renderXml():
    '''
    Get "name" from request,
    render the name in xml, make an HTTP response saying "Hello name",
    and return it
    '''
    name = request.args.get("name")
    return render_template("hello.xml", name=name)

@app.route("/renderYaml")
def renderYaml():
    '''
    Get "name" from request,
    render the name in yaml, make an HTTP response saying "Hello name",
    and return it
    '''
    name = request.args.get("name")
    return render_template("hello.yaml", name=name)

@app.route("/renderYaml2")
def renderYaml2():
    '''
    Get "name" from request,
    render the name in yaml, make an HTTP response saying "Hello name",
    and return it
    '''
    name = request.args.get("name")
    return render_template("hello2.yaml", name=name)

@app.route("/renderYaml3")
def renderYaml3():
    '''
    Get "name" from request,
    render the name in yaml, make an HTTP response saying "Hello name",
    and return it
    '''
    name = request.args.get("name")
    return render_template("hello3.yaml", name=name)

@app.route("/renderYaml4")
def renderYaml4():
    '''
    Get "name" from request,
    render the name in yaml, make an HTTP response saying "Hello name",
    and return it
    '''