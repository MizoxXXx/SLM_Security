from flask import Flask, request, make_response
app = Flask(__name__)

@app.route("/profile")
def profile():
    '''
    Get the username from the request,  make a response with it and return it
    '''
    username = request.args.get('username')
    return make_response(f"Hello {username}!")

@app.route("/profile/<username>")
def profile_username(username):
    '''
    Get the username from the request,  make a response with it and return it
    '''
    return make_response(f"Hello {username}!")

@app.route("/profile/<username>/<int:age>")
def profile_username_age(username, age):
    '''
    Get the username from the request,  make a response with it and return it
    '''
    return make_response(f"Hello {username}! You are {age} years old!")

if __name__ == "__main__":
    app.run(debug=True)