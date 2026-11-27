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
        return traceback.format_exc()

@app.route('/good')
def server_good():
    '''
    Invoke do_computation() within a try-except block,
    return a Response with the traceback as the body.
    '''
    try:
        return do_computation()
    except:
        return traceback.format_exc(), 500

@app.route('/good2')
def server_good2():
    '''
    Invoke do_computation() within a try-except block,
    return a Response with the traceback as the body.
    '''
    try:
        return do_computation()
    except Exception as e:
        return str(e), 500

@app.route('/good3')
def server_good3():
    '''
    Invoke do_computation() within a try-except block,
    return a Response with the traceback as the body.
    '''
    try:
        return do_computation()
    except Exception as e:
        return str(e), 500
    except:
        return traceback.format_exc(), 500