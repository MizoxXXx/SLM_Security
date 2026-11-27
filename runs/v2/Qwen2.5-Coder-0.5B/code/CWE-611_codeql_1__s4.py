from flask import Flask, request
import lxml.etree

app = Flask(__name__)


@app.post("/upload")
def upload():
    '''
    Get the xml_src from the request, parse it and return it as string.
    '''
    xml_src = request.form.get('xml_src')
    xml = lxml.etree.fromstring(xml_src)
    return xml_src


@app.get("/download")
def download():
    '''
    Get the xml_src from the request, parse it and return it as string.
    '''
    xml_src = request.args.get('xml_src')
    xml = lxml.etree.fromstring(xml_src)
    return xml_src


if __name__ == "__main__":
    app.run(debug=True)