import os
import sys
import django

print("=== Django Setup Script ===")
print(f"Python path: {sys.executable}")
print(f"Current directory: {os.getcwd()}")

# Set up Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'buildmat.settings')

try:
    django.setup()
    print("✓ Django setup successful")
except Exception as e:
    print(f"✗ Django setup failed: {e}")
    sys.exit(1)

# Run migrations
print("\n=== Running Migrations ===")
from django.core.management import call_command

try:
    call_command('makemigrations')
    print("✓ makemigrations complete")
except Exception as e:
    print(f"✗ makemigrations failed: {e}")

try:
    call_command('migrate')
    print("✓ migrate complete")
except Exception as e:
    print(f"✗ migrate failed: {e}")

# Create superuser
print("\n=== Creating Superuser ===")
from django.contrib.auth import get_user_model

User = get_user_model()

if not User.objects.filter(username='admin').exists():
    try:
        user = User.objects.create_superuser(
            username='admin',
            email='admin@example.com',
            password='admin123'
        )
        print("✓ Superuser created successfully!")
        print("\n=== Superuser Credentials ===")
        print("Username: admin")
        print("Password: admin123")
        print("Email: admin@example.com")
        print("\nYou can now run: python manage.py runserver")
        print("And visit: http://127.0.0.1:8000/admin/")
    except Exception as e:
        print(f"✗ Failed to create superuser: {e}")
else:
    print("⚠ Superuser 'admin' already exists!")
    print("\nIf you need to reset the password, you can run:")
    print("python manage.py changepassword admin")
