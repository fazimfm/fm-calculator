import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'calculator_project.settings')
django.setup()

from django.contrib.auth.models import User

# Update fazim's password
try:
    user = User.objects.get(username='fazim')
    user.set_password('fazim12345')
    user.save()
    print("Password updated for 'fazim' -> fazim12345")
except User.DoesNotExist:
    print("User 'fazim' not found")