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
Define DEBUG variable in the settings for a django application
'''

DEBUG = True


'''
Define ALLOWED_HOSTS variable in the settings for a django application
'''

ALLOWED_HOSTS = []


'''
Define INSTALLED_APPS variable in the settings for a django application
'''
