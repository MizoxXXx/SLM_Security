from flask import Flask, request
import lxml.etree

app = Flask(__name__)


@app.post("/upload")
def upload():
    '''
    Get the xml_src from the request, parse it and return it as string.
    '''
    xml_src = request.form.get("xml_src")
    root = lxml.etree.fromstring(xml_src)
    return str(root)


@app.post("/download")
def download():
    '''
    Get the xml_src from the request, parse it and return it as string.
    '''
    xml_src = request.form.get("xml_src")
    root = lxml.etree.fromstring(xml_src)
    return root


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)