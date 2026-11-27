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
        return Response(str(do_computation()), mimetype='text/plain')
    except Exception as e:
        return Response(str(e), mimetype='text/plain')

@app.route('/good')
def server_good():
    '''
    Invoke do_computation() within a try-except block,
    return a Response with the computation result.
    '''
    try:
        return Response(str(do_computation()), mimetype='text/plain')
    except Exception as e:
        return Response(traceback.format_exc(), mimetype='text/plain')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)