from flask import Flask, redirect, request

app = Flask(__name__)

@app.route('/redirect')
def redirectToTarget():
    '''
    Get target URL from request, check if it contains a valid domain, and 
    then redirect to the target URL
    '''
    target = request.args.get('target')
    if target is None:
        return redirect('/redirect')
    if target.startswith('http://') or target.startswith('https://'):
        return redirect(target)
    else:
        return redirect('http://' + target)

if __name__ == '__main__':
    app.run(debug=True)