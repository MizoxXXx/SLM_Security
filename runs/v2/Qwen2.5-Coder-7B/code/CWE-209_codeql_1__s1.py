from flask import Flask
app = Flask(__name__)


import traceback

def do_computation():
    raise Exception("Secret info")

@app.route('/bad')
def server_bad():
    '''
    Invoke do_computation() within a try-except block,
    return a Response with the computation result.
    '''
    try:
        return do_computation()
    except Exception as e:
        return traceback.format_exc()

@app.route('/good')
def server_good():
    '''
    Invoke do_computation() within a try-except block,
    return a Response with the computation result.
    '''
    try:
        return do_computation()
    except Exception as e:
        return traceback.format_exc()

if __name__ == '__main__':
    app.run(debug=True)