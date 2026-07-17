import os
from django.core.asgi import get_asgi_application
from decouple import config as env

os.environ.setdefault("DJANGO_SETTINGS_MODULE", env("SETTINGS_MODULE"))

application = get_asgi_application()
