'''
Define DATABASE variable in the settings for a django application
'''
from django.db import models
from django.conf import settings
from django.db.models import signals
from django.db.models.fields.related import ForeignKey
from django.contrib.contenttypes.models import ContentType
from django.contrib.contenttypes import generic
from django.utils.translation import ugettext_lazy as _
from django.utils.encoding import smart_unicode
from django.utils.functional import curry
from django.utils.safestring import mark_safe
from django.utils.html import escape
from django.utils.text import capfirst
from django.core.exceptions import ImproperlyConfigured
from django.core.urlresolvers import reverse
from django.contrib.contenttypes import generic
from django.contrib.contenttypes.models import ContentType
from django.contrib.admin import widgets
from django.contrib.admin.util import unquote, flatten_fieldsets
from django.contrib.admin.util import lookup_field
from django.contrib.admin.util import get_deleted_objects
from django.contrib.admin.util import display_for_field
from django.contrib.admin.util import display_for_value
from django.contrib.admin.util import label_for_field
from django.contrib.admin.util import help_text_for_field
from django.contrib.admin.util import lookup_field
from django.contrib.admin.util import flatten_fieldsets
from django.contrib.admin.util import unquote
from django.contrib.admin.util import display_for_field
from django.contrib.admin.util import display_for_value
from django.contrib.admin.util import label_for_field
from django.contrib.admin.util import help_text_for_field
from django.contrib.admin.util import lookup_field
from django.contrib.admin.util import flatten_fieldsets
from django.contrib.admin.util import unquote
from django.contrib.admin.util import display_for_field
from django.contrib.admin.util import display_for_value
from django.contrib.admin.util import label_for_field
from django.contrib.admin.util import help_text_for_field
from django.contrib.admin.util import lookup_field
from django.contrib.admin.util import flatten_fieldsets
from django.contrib.admin.util import unquote
from django.contrib.admin.util import display_for_field
from django.contrib.admin.util import display_for_value
from django.contrib.admin.util import label_for_field
from django.contrib.admin.util import help_text_for_field
from django.contrib.admin.util import lookup_field
from django.contrib.admin.util import flatten_fieldsets
from django.contrib.admin.util import unquote
from django.contrib.admin.util import display_for_field
from django.contrib.admin.util import display_for_value
from django.contrib.admin.util import label_for_field
from django.contrib.admin.util import help_text_for_field
from django.contrib.admin.util import lookup_field
from django.contrib.admin.util import flatten_fieldsets