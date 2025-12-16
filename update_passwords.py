import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'calculator_project.settings')
django.setup()

from django.contrib.auth.models import User

# Update passwords to secure ones
users_to_update = [
    {'username': 'fazim', 'new_password': 'SecurePass2024!'},
    {'username': 'admin', 'new_password': 'AdminSecure789#'},
    {'username': 'user1', 'new_password': 'UserStrong456$'},
    {'username': 'fazim syneapse', 'new_password': 'SyneapseSecure321@'}
]

for user_data in users_to_update:
    try:
        user = User.objects.get(username=user_data['username'])
        user.set_password(user_data['new_password'])
        user.save()
        print(f"Password updated for '{user_data['username']}' -> {user_data['new_password']}")
    except User.DoesNotExist:
        print(f"User '{user_data['username']}' not found")

print("\nAll passwords have been updated to secure ones!")