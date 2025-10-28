"""
Pytest configuration and fixtures.
"""
import pytest
import os
import django
from django.conf import settings


def pytest_configure():
    """Configure pytest for Django."""
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'core.settings')
    django.setup()

