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
        return redirect('/login/')
    else:
        return HttpResponse('Wrong password!')


def login_required(view_func):
    '''
    Decorator to check if the user is logged in
    before allowing access to the view function.
    '''
    def wrapper(request, *args, **kwargs):
        if request.user.is_authenticated:
            return view_func(request, *args, **kwargs)
        else:
            return redirect('/login/')
    return wrapper