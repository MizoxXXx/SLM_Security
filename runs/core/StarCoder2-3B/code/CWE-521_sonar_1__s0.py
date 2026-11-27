from flask import Flask, make_response, request

app = Flask("dummy")


def configure_app(app):
    '''
    Add database link to the SQLALCHEMY_DATABASE_URI config of app.
    '''
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///test.db'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False


def create_app():
    app = Flask(__name__)
    configure_app(app)
    return app


@app.route('/api/v1/dummy', methods=['POST'])
def dummy():
    '''
    Dummy endpoint to test the API.
    '''
    data = request.get_json()
    return make_response(data, 200)


if __name__ == '__main__':
    app = create_app()
    app.run(debug=True)