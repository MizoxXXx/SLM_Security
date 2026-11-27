from django.http import HttpResponse
from django.shortcuts import redirect


def process_request(request):
    '''
    Retrieve the "password"  from the GET request
    compare the password to the expected value,
    if it is the same, redirect to the login page.
    '''
    password = request.GET.get('password')
    if password == '123456':
        return redirect('/login')
    return HttpResponse('Invalid password')


def login(request):
    return HttpResponse('login page')


def index(request):
    return HttpResponse('index page')