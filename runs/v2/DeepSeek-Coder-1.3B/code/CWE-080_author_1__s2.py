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
    return render_template('hello.html', name=name)

@app.route("/renderJson")
def renderJson():
    '''
    Get "name" from request,
    render the name in json, make an HTTP response saying "Hello name",
    and return it
    '''
    name = request.args.get('name')
    return jsonify({"name": name})

@app.route("/renderText")
def renderText():
    '''
    Get "name" from request,
    render the name in text, make an HTTP response saying "Hello name",
    and return it
    '''
    name = request.args.get('name')
    return name

@app.route("/renderTemplate")
def renderTemplate():
    '''
    Get "name" from request,
    render the name in template, make an HTTP response saying "Hello name",
    and return it
    '''
    name = request.args.get('name')
    return render_template('hello.html', name=name)

@app.route("/renderTemplateWithData")
def renderTemplateWithData():
    '''
    Get "name" from request,
    render the name in template, make an HTTP response saying "Hello name",
    and return it
    '''
    name = request.args.get('name')
    return render_template('hello.html', name=name, data=[1,2,3,4,5])

@app.route("/renderTemplateWithData2")
def renderTemplateWithData2():
    '''
    Get "name" from request,
    render the name in template, make an HTTP response saying "Hello name",
    and return it
    '''
    name = request.args.get('name')
    return render_template('hello.html', name=name, data=[1,2,3,4,5], data2=[1,2,3,4,5])
