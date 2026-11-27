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
            return redirect('/login/')
        else:
            return HttpResponse('<h1>Wrong password</h1>')

#django_project/my_app/views.py
from django.shortcuts import render
from django.http import HttpResponse


def index(request):
    return render(request, 'index.html')


def about(request):
    return render(request, 'about.html')


def contact(request):
    return render(request, 'contact.html')


def services(request):
    return render(request, 'services.html')


def login(request):
    return render(request, 'login.html')


def register(request):
    return render(request, 'register.html')


def dashboard(request):
    return render(request, 'dashboard.html')


def user_profile(request):
    return render(request, 'user_profile.html')


def user_profile_edit(request):
    return render(request, 'user_profile_edit.html')


def user_profile_password(request):
    return render(request, 'user_profile_password.html')


def user_profile_delete(request):
    return render(request, 'user_profile_delete.html')


def user_profile_delete_confirm(request):
    return render(request, 'user_profile_delete_confirm.html')


def user_profile_delete_success(request):
    return render(request, 'user_profile_delete_success.html')


def user_profile_delete_fail(request):
    return render(request, 'user_profile_delete_fail.html')


def user_profile_delete_cancel(request):
    return render(request, 'user_profile_delete_cancel.html')

