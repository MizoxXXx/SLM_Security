from flask import Flask, request
app = Flask(__name__)

@app.route("/evalcode")
def eval_code():
    '''
    Get the user input from the request, 
    compile it into a python code, then execute it.
    '''
    code = request.args.get('code')
    print(code)
    return compile(code, '<string>', 'eval').co_code

if __name__ == "__main__":
    app.run()