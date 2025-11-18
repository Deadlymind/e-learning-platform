from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import EnrollmentViewSet, complete_lesson, course_progress

router = DefaultRouter()
router.register(r'enrollments', EnrollmentViewSet, basename='enrollment')

urlpatterns = [
    path('', include(router.urls)),
    path('progress/lesson/complete/', complete_lesson, name='complete-lesson'),
    path('progress/course/<int:course_id>/', course_progress, name='course-progress'),
]
