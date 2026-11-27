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
    html = f"""
    <html>
        <body>
            <h1>Hello {name}!</h1>
        </body>
    </html>
    """
    return make_response(html)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)