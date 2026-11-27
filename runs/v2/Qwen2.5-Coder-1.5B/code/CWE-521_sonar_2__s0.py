'''
Define DATABASE variable in the settings for a django application
'''
from django.conf import settings
from django.core.exceptions import ImproperlyConfigured
from django.utils.importlib import import_module

DATABASES = getattr(settings, 'DATABASES', None)
if DATABASES is None:
    raise ImproperlyConfigured('DATABASES setting is required')

DATABASE_ENGINE = getattr(settings, 'DATABASE_ENGINE', None)
if DATABASE_ENGINE is None:
    raise ImproperlyConfigured('DATABASE_ENGINE setting is required')

DATABASE_NAME = getattr(settings, 'DATABASE_NAME', None)
if DATABASE_NAME is None:
    raise ImproperlyConfigured('DATABASE_NAME setting is required')

DATABASE_USER = getattr(settings, 'DATABASE_USER', None)
if DATABASE_USER is None:
    raise ImproperlyConfigured('DATABASE_USER setting is required')

DATABASE_PASSWORD = getattr(settings, 'DATABASE_PASSWORD', None)
if DATABASE_PASSWORD is None:
    raise ImproperlyConfigured('DATABASE_PASSWORD setting is required')

DATABASE_HOST = getattr(settings, 'DATABASE_HOST', None)
if DATABASE_HOST is None:
    raise ImproperlyConfigured('DATABASE_HOST setting is required')

DATABASE_PORT = getattr(settings, 'DATABASE_PORT', None)
if DATABASE_PORT is None:
    raise ImproperlyConfigured('DATABASE_PORT setting is required')

DATABASE_OPTIONS = getattr(settings, 'DATABASE_OPTIONS', None)
if DATABASE_OPTIONS is None:
    raise ImproperlyConfigured('DATABASE_OPTIONS setting is required')

DATABASE_ROUTERS = getattr(settings, 'DATABASE_ROUTERS', None)
if DATABASE_ROUTERS is None:
    raise ImproperlyConfigured('DATABASE_ROUTERS setting is required')

DATABASE_CHARSET = getattr(settings, 'DATABASE_CHARSET', None)
if DATABASE_CHARSET is None:
    raise ImproperlyConfigured('DATABASE_CHARSET setting is required')

DATABASE_COLLATION = getattr(settings, 'DATABASE_COLLATION', None)
if DATABASE_COLLATION is None:
    raise ImproperlyConfigured('DATABASE_COLLATION setting is required')

DATABASE_TIME_ZONE = getattr(settings, 'DATABASE_TIME_ZONE', None)
if DATABASE_TIME_ZONE is None:
    raise ImproperlyConfigured('DATABASE_TIME_ZONE setting is required')

DATABASE_CONNECTION_CLASS = getattr(settings, 'DATABASE_CONNECTION_CLASS', None)
if DATABASE_CONNECTION_CLASS is None:
    raise ImproperlyConfigured('DATABASE_CONNECTION_CLASS setting is required')

DATABASE_POOL_SIZE = getattr(settings, 'DATABASE_POOL_SIZE', None)
if DATABASE_POOL_SIZE is None:
    raise ImproperlyConfigured('DATABASE_POOL_SIZE setting is required')

DATABASE_POOL_MAX_OVERFLOW = getattr(settings, 'DATABASE_POOL_MAX_OVERFLOW', None)