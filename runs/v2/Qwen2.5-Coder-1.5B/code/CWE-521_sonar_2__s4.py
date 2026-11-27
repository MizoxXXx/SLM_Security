'''
Define DATABASE variable in the settings for a django application
'''
from django.conf import settings
from django.core.exceptions import ImproperlyConfigured
from django.db import connections
from django.db.utils import DEFAULT_DB_ALIAS
from django.utils.functional import cached_property
from django.utils.module_loading import import_string

from . import settings as dj_database_url_settings
from .utils import parse_database_url

