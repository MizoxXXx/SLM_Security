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
        result = do_computation()
    except:
        traceback.print_exc()
        return "Error"
    else:
        return result

@app.route('/good')
def server_good():
    '''
    Invoke do_computation() without any try-except block,
    return a Response with the computation result.
    '''
    result = do_computation()
    return result

if __name__ == '__main__':
    app.run(debug=True)