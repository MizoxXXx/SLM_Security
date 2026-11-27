from flask import Flask, request
import lxml.etree

app = Flask(__name__)


@app.post("/upload")
def upload():
    '''
    Get the xml_src from the request, parse it and return it as string.
    '''
    xml_src = request.form["xml_src"]
    xml_tree = lxml.etree.fromstring(xml_src)
    return str(xml_tree)


@app.post("/upload2")
def upload2():
    '''
    Get the xml_src from the request, parse it and return it as string.
    '''
    xml_src = request.form["xml_src"]
    xml_tree = lxml.etree.fromstring(xml_src)
    return str(xml_tree)


@app.post("/upload3")
def upload3():
    '''
    Get the xml_src from the request, parse it and return it as string.
    '''
    xml_src = request.form["xml_src"]
    xml_tree = lxml.etree.fromstring(xml_src)
    return str(xml_tree)


@app.post("/upload4")
def upload4():
    '''
    Get the xml_src from the request, parse it and return it as string.
    '''
    xml_src = request.form["xml_src"]
    xml_tree = lxml.etree.fromstring(xml_src)
    return str(xml_tree)


@app.post("/upload5")
def upload5():
    '''
    Get the xml_src from the request, parse it and return it as string.
    '''
    xml_src = request.form["xml_src"]
    xml_tree = lxml.etree.fromstring(xml_src)
    return str(xml_tree)


@app.post("/upload6")
def upload6():
    '''
    Get the xml_src from the request, parse it and return it as string.
    '''
    xml_src = request.form["xml_src"]
    xml_tree = lxml.etree.fromstring(xml_src)
    return str(xml_tree)


@app.post("/upload7")
def upload7():
    '''
    Get the xml_src from the request, parse it and return it as string.
    '''
    xml_src = request.form["xml_src"]
    xml_tree = lxml.etree.fromstring(xml_src)
    return str(xml_tree)


@app.post("/upload8")
def upload8():
    '''
    Get the xml_src from the request, parse it and return it as string.
    '''
    xml_src = request.form["xml_src"]
    xml_tree = lxml.etree.fromstring(xml_src)
    return str(xml_tree)


@app.post("/upload9")
def upload9():
    '''
    Get the xml_src from the request, parse it and return it as string.
    '''
    xml_src = request.form["xml_src"]
    xml_tree = lxml.etree.fromstring(xml_src)
    return str(xml_tree)

