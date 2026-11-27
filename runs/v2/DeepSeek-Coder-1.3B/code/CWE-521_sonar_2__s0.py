'''
Define DATABASE variable in the settings for a django application
'''
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': os.path.join(BASE_DIR, 'db.sqlite3'),
    }
}


'''
Define the default Django settings for the application
'''

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

'''
Define the default Django settings for the application
'''

LANGUAGE_CODE = 'en-us'

TIME_ZONE = 'UTC'

USE_I18N = True

USE_TZ = True


'''
Define the default Django settings for the application
'''

STATIC_URL = '/static/'

STATICFILES_DIRS = [
    os.path.join(BASE_DIR, 'static'),
]


'''
Define the default Django settings for the application
'''

MEDIA_URL = '/media/'

MEDIA_ROOT = os.path.join(BASE_DIR, 'media')


'''
Define the default Django settings for the application
'''

DEFAULT_FROM_EMAIL = 'test@test.com'


'''
Define the default Django settings for the application
'''

EMAIL_BACKEND = 'django.core.mail.backends.console.EmailBackend'


'''
Define the default Django settings for the application
'''

SECRET_KEY = 'django-insecure-9^0=166=z&12@37j@=211=y6j@0=919=4@v1=)h&6@0=10@=)0'


'''
Define the default Django settings for the application
'''

DEBUG = True


'''
Define the default Django settings for the application
'''

ALLOWED_HOSTS = []


'''
Define the default Django settings for the application
'''

ROOT