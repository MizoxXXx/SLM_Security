'''
Define DATABASE variable in the settings for a django application
'''
import os
import sys
import django
from django.conf import settings
from django.core.management import call_command

# Define settings for Django
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.append(BASE_DIR)