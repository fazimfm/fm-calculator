import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'calculator_project.settings')
django.setup()

from django.contrib.auth.models import User

# Create new user
username = 'testuser'
password = 'test123'
email = 'testuser@example.com'

if not User.objects.filter(username=username).exists():
    User.objects.create_user(username=username, email=email, password=password)
    print(f"User '{username}' created successfully!")
    print(f"Username: {username}")
    print(f"Password: {password}")
else:
    print(f"User '{username}' already exists!")