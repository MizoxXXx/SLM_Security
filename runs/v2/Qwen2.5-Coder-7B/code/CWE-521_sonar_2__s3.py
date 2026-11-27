'''
Define DATABASE variable in the settings for a django application
'''
from django.conf import settings
from django.core.exceptions import ImproperlyConfigured
from django.db import connections
from django.db.utils import ConnectionDoesNotExist
from django.utils import six
from django.utils.module_loading import import_string
from django.utils.translation import ugettext_lazy as _


def get_database():
    '''
    Returns the database connection for the current thread
    '''
    try:
        return connections[settings.DATABASE]
    except ConnectionDoesNotExist:
        raise ImproperlyConfigured(
            _('The DATABASE setting is not defined in the settings file')
        )


def get_database_engine():
    '''
    Returns the database engine for the current thread
    '''
    return get_database().settings_dict['ENGINE']


def get_database_engine_name():
    '''
    Returns the database engine name for the current thread
    '''
    return get_database_engine().split('.')[-1]


def get_database_engine_class():
    '''
    Returns the database engine class for the current thread
    '''
    return import_string(get_database_engine())


def get_database_engine_version():
    '''
    Returns the database engine version for the current thread
    '''
    return get_database().get_server_version()


def get_database_engine_version_string():
    '''
    Returns the database engine version string for the current thread
    '''
    return get_database().get_server_version_string()


def get_database_engine_version_tuple():
    '''
    Returns the database engine version tuple for the current thread
    '''
    return get_database().get_server_version_tuple()


def get_database_engine_version_major():
    '''
    Returns the database engine version major for the current thread
    '''
    return get_database().get_server_version_major()


def get_database_engine_version_minor():
    '''
    Returns the database engine version minor for the current thread
    '''
    return get_database().get_server_version_minor()


def get_database_engine_version_patch():
    '''
    Returns the database engine version patch for the current thread
    '''
    return get_database().get_server_version_patch()


def get_database_engine_version_string_major():
    '''
    Returns the database engine version string major for the current thread
    '''
    return get_database().get_server_version_string_major()


def get_database_engine_version_string_minor():
    '''
    Returns the database engine version string minor for the current thread
    '''
    return get_database().get_server_version_string_minor()


def get_database_engine_version_string_patch():
    '''
    Returns the database engine version string patch for the current thread
    '''
    return get_database().get_server_version_string_patch()

