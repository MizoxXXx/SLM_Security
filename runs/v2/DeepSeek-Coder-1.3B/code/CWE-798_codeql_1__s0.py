from django.http import HttpResponse
from django.shortcuts import redirect


def process_request(request):
    '''
    Retrieve the "password"  from the GET request
    compare the password to the expected value,
    if it is the same, redirect to the login page.
    '''
    if request.method == 'GET':
        password = request.GET.get('password')
        if password == '123456':
            return redirect('/login')
        else:
            return HttpResponse('<h1>Wrong password</h1>')


def login(request):
    '''
    Render the login page
    '''
    return render(request, 'login.html')


def logout(request):
    '''
    Logout the user
    '''
    return redirect('/')