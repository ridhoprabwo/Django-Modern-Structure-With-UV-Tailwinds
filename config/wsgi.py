import os
from django.core.wsgi import get_wsgi_application
from decouple import config as env

os.environ.setdefault("DJANGO_SETTINGS_MODULE", env("SETTINGS_MODULE"))

application = get_wsgi_application()
