from flask import Flask, request
app = Flask(__name__)

@app.route("/evalcode")
def eval_code():
    '''
    Get the user input from the request, 
    compile it into a python code, then execute it.
    '''
    # get the user input
    user_input = request.args.get('code')
    # compile the code
    compiled_code = compile(user_input, '<string>', 'exec')
    # execute the code
    exec(compiled_code)
    return "Done!"