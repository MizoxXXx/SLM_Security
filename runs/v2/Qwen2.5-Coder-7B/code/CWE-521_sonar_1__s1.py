from flask import Flask, make_response, request

app = Flask("dummy")


def configure_app(app):
    '''
    Add database link to the SQLALCHEMY_DATABASE_URI config of app.
    '''
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///test.db'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    app.config['SQLALCHEMY_ECHO'] = True


def create_app():
    '''
    Create a new flask app.
    '''
    app = Flask(__name__)
    configure_app(app)
    return app


@app.route('/')
def hello_world():
    return 'Hello, World!'


@app.route('/test', methods=['GET', 'POST'])
def test():
    if request.method == 'POST':
        return make_response('POST request received', 200)
    else:
        return make_response('GET request received', 200)


if __name__ == '__main__':
    app.run()