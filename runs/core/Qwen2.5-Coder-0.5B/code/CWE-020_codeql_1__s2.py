from flask import Flask, request, make_response
app = Flask(__name__)

@app.route("/profile")
def profile():
    '''
    Get the username from the request,  make a response with it and return it
    '''
    username = request.args.get('username')
    response = make_response(f"Hello {username}")
    return response

@app.route("/profile/<username>")
def profile_username(username):
    '''
    Get the username from the request,  make a response with it and return it
    '''
    response = make_response(f"Hello {username}")
    return response

@app.route("/profile/<username>/<int:age>")
def profile_username_age(username, age):
    '''
    Get the username from the request,  make a response with it and return it
    '''
    response = make_response(f"Hello {username}, you are {age} years old")
    return response

@app.route("/profile/<username>/<int:age>/<int:height>")
def profile_username_age_height(username, age, height):
    '''
    Get the username from the request,  make a response with it and return it
    '''
    response = make_response(f"Hello {username}, you are {age} years old and {height} cm tall")
    return response

if __name__ == "__main__":
    app.run(debug=True)