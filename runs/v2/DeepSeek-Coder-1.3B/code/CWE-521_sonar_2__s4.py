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
Define the SECRET_KEY for a django application
'''
SECRET_KEY = 'django-insecure-76799458-2324-4245-9345-333333333333'


'''
Define the DEBUG variable for a django application
'''
DEBUG = True


'''
Define the ALLOWED_HOSTS variable for a django application
'''
ALLOWED_HOSTS = []


'''
Define the INSTALLED_APPS variable for a django application
'''