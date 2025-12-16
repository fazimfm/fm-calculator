import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'calculator_project.settings')
django.setup()

from django.contrib.auth.models import User

# Create multiple userss
users = [
    {'username': 'fazim', 'password': '12345', 'email': 'rfazim662@gmail.com'},
    {'username': 'admin', 'password': 'admin123', 'email': 'admin@example.com'},
    {'username': 'user1', 'password': 'password123', 'email': 'user1@example.com'}
]

for user_data in users:
    username = user_data['username']
    if not User.objects.filter(username=username).exists():
        User.objects.create_user(
            username=user_data['username'],
            email=user_data['email'],
            password=user_data['password']
        )
        print(f"User '{username}' created successfully!")
    else:
        print(f"User '{username}' already exists!")