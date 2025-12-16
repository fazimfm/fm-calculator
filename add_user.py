import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'calculator_project.settings')
django.setup()

from django.contrib.auth.models import User

# Create new user
username = 'fazim syneapse'
password = '6789'
email = 'fazimsyneapse@example.com'

if not User.objects.filter(username=username).exists():
    User.objects.create_user(username=username, email=email, password=password)
    print(f"User '{username}' created successfully!")
else:
    print(f"User '{username}' already exists!")