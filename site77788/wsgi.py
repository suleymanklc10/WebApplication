"""
WSGI config for site77788 project.
"""

import os

from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'site77788.settings')

application = get_wsgi_application()
