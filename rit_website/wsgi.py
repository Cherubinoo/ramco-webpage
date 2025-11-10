"""
WSGI config for rit_website project.
"""

import os

from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'rit_website.settings')

application = get_wsgi_application()
