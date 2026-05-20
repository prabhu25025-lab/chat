import os

from django.core.wsgi import get_wsgi_application

# இங்க 'aibot.settings' அப்படின்னு கடைசில 's' ஓட கரெக்டா இருக்கணும் தம்பி!
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'aibot.settings')

application = get_wsgi_application()