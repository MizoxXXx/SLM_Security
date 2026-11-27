from flask import Flask, request
import lxml.etree

app = Flask(__name__)


@app.post("/upload")
def upload():
    '''
    Get the xml_src from the request, parse it and return it as string.
    '''
    xml_src = request.get_json()["xml_src"]
    xml = lxml.etree.fromstring(xml_src)
    return lxml.etree.tostring(xml, pretty_print=True).decode("utf-8")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)