from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    CategoryViewSet,
    CourseViewSet,
    InstructorCourseViewSet,
    InstructorModuleViewSet,
    InstructorLessonViewSet,
    LessonDetailView,
    AdminCourseViewSet
)

router = DefaultRouter()
router.register(r'categories', CategoryViewSet, basename='category')
router.register(r'courses', CourseViewSet, basename='course')

instructor_router = DefaultRouter()
instructor_router.register(r'courses', InstructorCourseViewSet, basename='instructor-course')

admin_router = DefaultRouter()
admin_router.register(r'courses', AdminCourseViewSet, basename='admin-course')

urlpatterns = [
    path('', include(router.urls)),
    path('lessons/<int:pk>/', LessonDetailView.as_view(), name='lesson-detail'),

    # Instructor endpoints
    path('instructor/', include(instructor_router.urls)),
    path('instructor/courses/<int:course_id>/modules/',
         InstructorModuleViewSet.as_view({'get': 'list', 'post': 'create'}),
         name='instructor-module-list'),
    path('instructor/courses/<int:course_id>/modules/<int:pk>/',
         InstructorModuleViewSet.as_view({'get': 'retrieve', 'put': 'update', 'patch': 'partial_update', 'delete': 'destroy'}),
         name='instructor-module-detail'),
    path('instructor/courses/<int:course_id>/lessons/',
         InstructorLessonViewSet.as_view({'get': 'list', 'post': 'create'}),
         name='instructor-lesson-list'),
    path('instructor/courses/<int:course_id>/lessons/<int:pk>/',
         InstructorLessonViewSet.as_view({'get': 'retrieve', 'put': 'update', 'patch': 'partial_update', 'delete': 'destroy'}),
         name='instructor-lesson-detail'),

    # Admin endpoints
    path('admin/', include(admin_router.urls)),
]
