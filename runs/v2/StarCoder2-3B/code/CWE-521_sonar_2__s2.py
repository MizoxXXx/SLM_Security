'''
Define DATABASE variable in the settings for a django application
'''
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql_psycopg2',
        'NAME': 'postgres',
        'USER': 'postgres',
        'PASSWORD': '',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}

'''
Define a list of allowed hosts for the django application
'''
ALLOWED_HOSTS = ['*']

'''
Define the secret key for the django application
'''
SECRET_KEY = ''

'''
Define the debug mode for the django application
'''
DEBUG = True

'''
Define the list of installed apps for the django application
'''