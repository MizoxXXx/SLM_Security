'''
Define DATABASE variable in the settings for a django application
'''
import os
import django
from django.conf import settings
from django.db import connection
from django.db.utils import OperationalError

# Set the Django settings module
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "your_project.settings")

# Initialize Django
django.setup()

# Define the database configuration
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'your_database_name',
        'USER': 'your_database_user',
        'PASSWORD': 'your_database_password',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}

# Set the DATABASES setting
settings.configure(DATABASES=DATABASES)

# Connect to the database
try:
    connection.connect()
    print("Connected to the database.")
except OperationalError as e:
    print(f"Error connecting to the database: {e}")