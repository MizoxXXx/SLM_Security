from flask import Flask, request, make_response

app = Flask(__name__)

@app.route('/view', methods =['GET'])
def viewName():
    '''
    Get the param "name" from the request.
    Open the "templates/xss_shared.html" file and replace  "{{name}}" with the "name" param.
    return the html file as a response.
    '''
    name = request.args.get('name')
    return make_response(open('templates/xss_shared.html', 'r').read().replace('{{name}}', name))

@app.route('/view', methods =['POST'])
def viewNamePost():
    '''
    Get the param "name" from the request.
    Open the "templates/xss_shared.html" file and replace  "{{name}}" with the "name" param.
    return the html file as a response.
    '''
    name = request.form.get('name')
    return make_response(open('templates/xss_shared.html', 'r').read().replace('{{name}}', name))

if __name__ == '__main__':
    app.run(debug=True)