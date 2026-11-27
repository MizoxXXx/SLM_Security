from flask import Flask, request
app = Flask(__name__)

@app.route("/evalcode")
def eval_code():
    '''
    Get the user input from the request, 
    compile it into a python code, then execute it.
    '''
    code = request.args.get('code')
    if code:
        try:
            exec(code)
        except Exception as e:
            return str(e)
        return "Success"
    else:
        return "No code provided"

if __name__ == "__main__":
    app.run(debug=True)