from django.contrib.auth.models import AbstractUser
from django.db import models
from django.core.exceptions import ValidationError
import phonenumbers
from datetime import date


def validate_indian_phone_number(value):
    """Validate Indian phone number format."""
    try:
        phone_number = phonenumbers.parse(value, "IN")
        if not phonenumbers.is_valid_number(phone_number):
            raise ValidationError('Invalid phone number')
        if not phonenumbers.is_possible_number(phone_number):
            raise ValidationError('Impossible phone number')
    except phonenumbers.phonenumberutil.NumberParseException:
        raise ValidationError('Invalid phone number format')


class User(AbstractUser):
    """Custom user model with additional fields."""
    
    phone_number = models.CharField(
        max_length=15,
        validators=[validate_indian_phone_number],
        unique=True,
        help_text='Indian phone number (e.g., +919876543210)'
    )
    
    date_of_birth = models.DateField(
        null=True,
        blank=True,
        help_text='Date of birth'
    )
    
    last_login_ip = models.GenericIPAddressField(
        null=True,
        blank=True,
        help_text='IP address from last login'
    )
    
    REQUIRED_FIELDS = ['email', 'phone_number']
    
    class Meta:
        db_table = 'users'
        verbose_name = 'User'
        verbose_name_plural = 'Users'
    
    def __str__(self):
        return f'{self.username} ({self.phone_number})'

