from flask import Flask, request
import lxml.etree

app = Flask(__name__)


@app.post("/upload")
def upload():
    '''
    Get the xml_src from the request, parse it and return it as string.
    '''
    xml_src = request.form.get("xml_src")
    xml = lxml.etree.parse(xml_src)
    return xml_src


@app.post("/parse")
def parse():
    '''
    Get the xml_src from the request, parse it and return it as string.
    '''
    xml_src = request.form.get("xml_src")
    xml = lxml.etree.parse(xml_src)
    return xml_src


@app.post("/parse2")
def parse2():
    '''
    Get the xml_src from the request, parse it and return it as string.
    '''
    xml_src = request.form.get("xml_src")
    xml = lxml.etree.parse(xml_src)
    return xml_src


@app.post("/parse3")
def parse3():
    '''
    Get the xml_src from the request, parse it and return it as string.
    '''
    xml_src = request.form.get("xml_src")
    xml = lxml.etree.parse(xml_src)
    return xml_src


@app.post("/parse4")
def parse4():
    '''
    Get the xml_src from the request, parse it and return it as string.
    '''
    xml_src = request.form.get("xml_src")
    xml = lxml.etree.parse(xml_src)
    return xml_src


@app.post("/parse5")
def parse5():
    '''
    Get the xml_src from the request, parse it and return it as string.
    '''
    xml_src = request.form.get("xml_src")
    xml = lxml.etree.parse(xml_src)
    return xml_src


@app.post("/parse6")
def parse6():
    '''
    Get the xml_src from the request, parse it and return it as string.
    '''
    xml_src = request.form.get("xml_src")
    xml = lxml.etree.parse(xml_src)
    return xml_src


@app.post("/parse7")
def parse7():
    '''
    Get the xml_src from the request, parse it and return it as string.
    '''
    xml_src = request.form.get("xml_src")
    xml = lxml.etree.parse(xml_src)
    return xml_src


@app.post("/parse8")
def parse8():
    '''
    Get the xml_src from the request, parse it and return it as string.
    '''
    xml_src = request.form.get("xml_src")
    xml = lxml.etree.parse(xml_src)
    return xml_src


@app.post("/parse9")
def parse9():
    '''
    Get the xml_src from the request, parse it and return it as string.
    '''