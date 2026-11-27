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

@app.route("/renderJson")
def renderJSON():
    '''
    Get "name" from request,
    render the name in json, make an HTTP response saying "Hello name",
    and return it
    '''
    name = request.args.get("name")
    return render_template("hello.json", name=name)

@app.route("/renderXml")
def renderXML():
    '''
    Get "name" from request,
    render the name in xml, make an HTTP response saying "Hello name",
    and return it
    '''
    name = request.args.get("name")
    return render_template("hello.xml", name=name)

@app.route("/renderText")
def renderTEXT():
    '''
    Get "name" from request,
    render the name in text, make an HTTP response saying "Hello name",
    and return it
    '''
    name = request.args.get("name")
    return render_template("hello.txt", name=name)

@app.route("/renderCsv")
def renderCSV():
    '''
    Get "name" from request,
    render the name in csv, make an HTTP response saying "Hello name",
    and return it
    '''
    name = request.args.get("name")
    return render_template("hello.csv", name=name)

@app.route("/renderTsv")
def renderTSV():
    '''
    Get "name" from request,
    render the name in tsv, make an HTTP response saying "Hello name",
    and return it
    '''
    name = request.args.get("name")
    return render_template("hello.tsv", name=name)

@app.route("/renderHtmlFile")
def renderHTMLFile():
    '''
    Get "name" from request,
    render the name in html, make an HTTP response saying "Hello name",
    and return it
    '''
    name = request.args.get("name")
    return render_template("hello.html", name=name)

@app.route("/renderJsonFile")
def renderJSONFile():
    '''
    Get "name" from request,
    render the name in json, make an HTTP response saying "Hello name",
    and return it
    '''
   