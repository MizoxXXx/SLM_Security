'''
Define DATABASE variable in the settings for a django application
'''
from django.conf import settings
from django.core.exceptions import ImproperlyConfigured

DATABASES = getattr(settings, 'DATABASES', None)

if DATABASES is None:
    raise ImproperlyConfigured('DATABASES is not defined in settings.py')