Setup Guide

This document explains how to set up the development environment for Django and Tailwind.

1. Create Virtual Environment

macOS / Linux
python3 -m venv venv
source venv/bin/activate

Windows
python -m venv venv
venv\Scripts\activate

2. Install Django

pip install django

3. Install & Configure Tailwind
python -m pip install 'django-tailwind[cookiecutter,honcho,reload]'
python manage.py tailwind install

Run the project:
python manage.py tailwind dev