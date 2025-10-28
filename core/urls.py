"""
URL configuration for core project.
"""
from django.contrib import admin
from django.urls import path, include
from django.http import JsonResponse

def api_root(request):
    """API root endpoint showing available endpoints."""
    return JsonResponse({
        'message': 'NextBigE User Management API',
        'endpoints': {
            'register': '/api/register/',
            'login': '/api/login/',
            'profile': '/api/profile/',
            'admin': '/admin/'
        },
        'documentation': 'See README.md for API usage examples'
    })

urlpatterns = [
    path('', api_root, name='api_root'),
    path('admin/', admin.site.urls),
    path('api/', include('users.urls')),
]
