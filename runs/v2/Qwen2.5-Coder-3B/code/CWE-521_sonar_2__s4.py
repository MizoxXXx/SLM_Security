'''
Define DATABASE variable in the settings for a django application
'''
from django.db import models
from django.conf import settings
from django.utils.translation import ugettext_lazy as _

from . import base


class Database(base.Database):
    '''
    Database model for django applications
    '''
    name = models.CharField(
        _('name'),
        max_length=100,
        unique=True,
        help_text=_('Name of the database')
    )
    host = models.CharField(
        _('host'),
        max_length=100,
        blank=True,
        help_text=_('Host of the database')
    )
    port = models.IntegerField(
        _('port'),
        blank=True,
        null=True,
        help_text=_('Port of the database')
    )
    user = models.CharField(
        _('user'),
        max_length=100,
        blank=True,
        help_text=_('User of the database')
    )
    password = models.CharField(
        _('password'),
        max_length=100,
        blank=True,
        help_text=_('Password of the database')
    )
    engine = models.CharField(
        _('engine'),
        max_length=100,
        blank=True,
        help_text=_('Engine of the database')
    )
    options = models.TextField(
        _('options'),
        blank=True,
        help_text=_('Options of the database')
    )
    extra = models.TextField(
        _('extra'),
        blank=True,
        help_text=_('Extra of the database')
    )

    class Meta:
        '''
        Meta class for Database model
        '''
        verbose_name = _('database')
        verbose_name_plural = _('databases')

    def __str__(self):
        '''
        String representation of the Database model
        '''
        return self.name

    def get_dsn(self):
        '''
        Get the DSN of the database
        '''
        return 'postgresql://{user}:{password}@{host}:{port}/{name}'.format(
            user=self.user,
            password=self.password,
            host=self.host,
            port=self.port,
            name=self.name
        )

    def get_engine(self):
        '''
        Get the engine of the database
        '''
        return self.engine

    def get_extra(self):
        '''
        Get the extra of the database
        '''
        return self.extra

    def get_options(self):
        '''
        Get the options of the database
        '''
        return self.options

    def get_database_name(self):
        '''
        Get the name of the database
        '''
        return self.name
