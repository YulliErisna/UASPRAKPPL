#!/bin/bash
echo "============================="
echo "  RecipeHub - Setup Script   "
echo "============================="

# Create virtual env
python -m venv venv
source venv/bin/activate

# Install deps
pip install django pillow

# Migrate
python manage.py migrate

# Seed data
python seed_data.py

echo ""
echo "Setup selesai!"
echo "Jalankan: python manage.py runserver"
echo "Buka: http://127.0.0.1:8000"
echo "Admin: http://127.0.0.1:8000/admin-panel/login/"
echo "Login: admin / admin123"
