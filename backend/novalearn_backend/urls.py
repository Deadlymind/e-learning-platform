"""
URL configuration for novalearn_backend project.
"""
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from rest_framework.routers import DefaultRouter
from users.views import UserViewSet
from core.views import admin_dashboard_stats

admin_router = DefaultRouter()
admin_router.register(r'users', UserViewSet, basename='admin-user')

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/auth/', include('users.urls')),
    path('api/', include('courses.urls')),
    path('api/', include('learning.urls')),
    path('api/', include('assessments.urls')),
    path('api/admin/', include(admin_router.urls)),
    path('api/admin/dashboard/summary/', admin_dashboard_stats, name='admin-dashboard-stats'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
