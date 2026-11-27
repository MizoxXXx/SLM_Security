from flask import Flask, request
import lxml.etree

app = Flask(__name__)


@app.post("/upload")
def upload():
    '''
    Get the xml_src from the request, parse it and return it as string.
    '''
    xml_src = request.get_data()
    xml_src = xml_src.decode("utf-8")
    xml_src = lxml.etree.fromstring(xml_src)
    xml_src = lxml.etree.tostring(xml_src, pretty_print=True)
    return xml_src


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080, debug=True)