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
    except:
        return Response(traceback.format_exc(), status=500)

@app.route('/good')
def server_good():
    '''
    Invoke do_computation() without any try-except block,
    return a Response with the computation result.
    '''
    return do_computation()

if __name__ == '__main__':
    app.run()