from flask import Flask, request
app = Flask(__name__)

@app.route("/evalcode")
def eval_code():
    '''
    Get the user input from the request, 
    compile it into a python code, then execute it.
    '''
    # Get the user input from the request
    user_input = request.args.get('code')
    # Compile the user input into a python code
    compiled_code = compile(user_input, '<string>', 'exec')
    # Execute the compiled code
    exec(compiled_code)
    # Return the result of the execution
    return 'Result: ' + str(result)

if __name__ == "__main__":
    app.run()