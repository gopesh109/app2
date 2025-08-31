from django_core.settings import *

INSTALLED_APPS += [
    'app2',
    'shared_models',
]

ROOT_URLCONF = 'app2.urls'
