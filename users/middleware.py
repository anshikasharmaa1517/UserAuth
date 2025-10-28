from django.utils.deprecation import MiddlewareMixin


class IPCaptureMiddleware(MiddlewareMixin):
    """Middleware to capture and store user's IP address."""
    
    def process_request(self, request):
        """Capture IP address from request."""
        x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
        if x_forwarded_for:
            ip = x_forwarded_for.split(',')[0]
        else:
            ip = request.META.get('REMOTE_ADDR')
        
        request.user_ip = ip
        return None

