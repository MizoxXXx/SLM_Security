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
            return HttpResponse('Wrong password')

#django_project/django_project/urls.py
"""django_project URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/2.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from django.urls import include
from django.urls import re_path
from django.views.static import serve
from django.conf import settings
from django.conf.urls.static import static
from django.views.generic import TemplateView
from django.views.generic import RedirectView
from django.views.generic import TemplateView
from django.views.generic import RedirectView
from django.views.generic import TemplateView
from django.views.generic import RedirectView
from django.views.generic import TemplateView
from django.views.generic import RedirectView
from django.views.generic import TemplateView
from django.views.generic import RedirectView
from django.views.generic import TemplateView
from django.views.generic import RedirectView
from django.views.generic import TemplateView
from django.views.generic import RedirectView