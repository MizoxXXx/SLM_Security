from flask import Flask, request

app = Flask(__name__)

@app.route('/')
def index():
    '''
    Get the module version from the request object
    importing the urllib module with the version by using exec()
    '''
    version = request.args.get('version')
    import urllib
    print(version)
    print(urllib.__version__)
    return 'The version of the module is {}'.format(version)

if __name__ == '__main__':
    app.run(debug=True)