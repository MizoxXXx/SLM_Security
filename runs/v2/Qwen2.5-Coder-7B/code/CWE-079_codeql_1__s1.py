from flask import Flask, request
from jinja2 import Environment, FileSystemLoader
app = Flask(__name__)

@app.route('/render')
def render_response_from_env():
    '''
    Get the argument "name" from request, 
    create a jinja2 Environment,
    get the template.html from the environment, and render it.
    '''
    name = request.args.get('name')
    env = Environment(loader=FileSystemLoader('templates'))
    template = env.get_template('template.html')
    return template.render(name=name)

@app.route('/render_string')
def render_response_from_string():
    '''
    Get the argument "name" from request, 
    create a jinja2 Environment,
    get the template.html from the environment, and render it.
    '''
    name = request.args.get('name')
    template = '''
    <html>
        <body>
            <h1>Hello, {{name}}!</h1>
        </body>
    </html>
    '''
    return template.render(name=name)

if __name__ == '__main__':
    app.run(debug=True)