from django.db.models.signals import post_save
from django.dispatch import receiver
from django.contrib.auth.signals import user_logged_in


@receiver(user_logged_in)
def capture_login_ip(sender, request, user, **kwargs):
    """Capture and store IP address on login."""
    if hasattr(request, 'user_ip'):
        user.last_login_ip = request.user_ip
        user.save(update_fields=['last_login_ip'])

