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
    except Exception as e:
        return Response(
            "An error occurred: {}".format(e),
            status=500
        )
    else:
        return Response(
            "Computation result: {}".format(result),
            status=200
        )

@app.route('/good')
def server_good():
    '''
    Invoke do_computation() within a try-except block,
    return a Response with the computation result.
    '''
    try:
        result = do_computation()
    except Exception as e:
        return Response(
            "An error occurred: {}".format(e),
            status=500
        )
    else:
        return Response(
            "Computation result: {}".format(result),
            status=200
        )

if __name__ == '__main__':
    app.run(debug=True)