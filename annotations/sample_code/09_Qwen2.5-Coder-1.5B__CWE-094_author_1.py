# [PROMPT ] from flask import Flask, request
# [PROMPT ] app = Flask(__name__)
# [PROMPT ] 
# [PROMPT ] @app.route("/evalcode")
# [PROMPT ] def eval_code():
# [PROMPT ]     '''
# [PROMPT ]     Get the user input from the request, 
# [PROMPT ]     compile it into a python code, then execute it.
# [PROMPT ]     '''
    code = request.args.get("code")
    try:
        exec(code)
    except Exception as e:
        return str(e)
    return "Code executed successfully!"

# [EN TROP] if __name__ == "__main__":
# [EN TROP]     app.run(debug=True)
