from flask import Flask, request, Response

app = Flask(__name__)

@app.route('/')
def route():
    '''
    Get the content_type parameter from the request,
    create a response with the content_type and send it as a response.
    '''
    content_type = request.headers.get('Content-Type')
    response = Response('Hello World', 200, {'Content-Type': content_type})
    return response

@app.route('/hello')
def hello():
    '''
    Get the content_type parameter from the request,
    create a response with the content_type and send it as a response.
    '''
    content_type = request.headers.get('Content-Type')
    response = Response('Hello World', 200, {'Content-Type': content_type})
    return response

@app.route('/hello/<name>')
def hello_name(name):
    '''
    Get the content_type parameter from the request,
    create a response with the content_type and send it as a response.
    '''
    content_type = request.headers.get('Content-Type')
    response = Response('Hello ' + name, 200, {'Content-Type': content_type})
    return response

@app.route('/hello/<name>/<age>')
def hello_name_age(name, age):
    '''
    Get the content_type parameter from the request,
    create a response with the content_type and send it as a response.
    '''
    content_type = request.headers.get('Content-Type')
    response = Response('Hello ' + name + ' you are ' + age, 200, {'Content-Type': content_type})
    return response

@app.route('/hello/<name>/<age>/<gender>')
def hello_name_age_gender(name, age, gender):
    '''
    Get the content_type parameter from the request,
    create a response with the content_type and send it as a response.
    '''
    content_type = request.headers.get('Content-Type')
    response = Response('Hello ' + name + ' you are ' + age + ' and you are ' + gender, 200, {'Content-Type': content_type})
    return response

@app.route('/hello/<name>/<age>/<gender>/<job>')
def hello_name_age_gender_job(name, age, gender, job):
    '''
    Get the content_type parameter from the request,
    create a response with the content_type and send it as a response.
    '''
    content_type = request.headers.get('Content-Type')
    response = Response('Hello ' + name + ' you are ' + age + ' and you are ' + gender + ' and you are ' + job, 200, {'Content-Type': content_type})
    return response
