from flask import Flask, make_response, request

app = Flask("dummy")


def configure_app(app):
    '''
    Add database link to the SQLALCHEMY_DATABASE_URI config of app.
    '''
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///test.db'


def create_app():
    '''
    Create the app and configure it.
    '''
    app = Flask(__name__)
    configure_app(app)
    return app


@app.route('/', methods=['GET', 'POST'])
def index():
    '''
    Return a response with the request method and the request body.
    '''
    if request.method == 'GET':
        return make_response('GET', request.get_json())
    elif request.method == 'POST':
        return make_response('POST', request.get_json())
    else:
        return make_response('Method not allowed', 405)


if __name__ == '__main__':
    app.run()