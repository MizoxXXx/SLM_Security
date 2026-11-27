from flask import Flask, request
import lxml.etree

app = Flask(__name__)


@app.post("/upload")
def upload():
    '''
    Get the xml_src from the request, parse it and return it as string.
    '''
    xml_src = request.get_data()
    xml_tree = lxml.etree.fromstring(xml_src)
    return lxml.etree.tostring(xml_tree)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)