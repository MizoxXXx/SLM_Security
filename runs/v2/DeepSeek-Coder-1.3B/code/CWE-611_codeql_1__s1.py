from flask import Flask, request
import lxml.etree

app = Flask(__name__)


@app.post("/upload")
def upload():
    '''
    Get the xml_src from the request, parse it and return it as string.
    '''
    xml_src = request.form.get("xml_src")
    xml_src = lxml.etree.fromstring(xml_src.encode("utf-8"))
    return str(xml_src)


if __name__ == "__main__":
    app.run(debug=True)