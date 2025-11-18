from rest_framework import viewsets, generics, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticatedOrReadOnly, IsAuthenticated
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter

from .models import Category, Course, Module, Lesson
from .serializers import (
    CategorySerializer,
    CourseListSerializer,
    CourseDetailSerializer,
    CourseCreateUpdateSerializer,
    ModuleSerializer,
    LessonSerializer
)
from core.permissions import IsInstructor, IsCourseInstructor, IsAdmin


class CategoryViewSet(viewsets.ReadOnlyModelViewSet):
    """List and retrieve categories"""
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    lookup_field = 'slug'


class CourseViewSet(viewsets.ReadOnlyModelViewSet):
    """Public course listing and detail views"""
    queryset = Course.objects.filter(is_published=True)
    permission_classes = (IsAuthenticatedOrReadOnly,)
    filter_backends = (DjangoFilterBackend, SearchFilter, OrderingFilter)
    filterset_fields = ('category', 'level', 'language')
    search_fields = ('title', 'short_description', 'long_description')
    ordering_fields = ('created_at', 'title')
    lookup_field = 'slug'

    def get_serializer_class(self):
        if self.action == 'retrieve':
            return CourseDetailSerializer
        return CourseListSerializer

    @action(detail=True, methods=['get'])
    def modules(self, request, slug=None):
        """Get course modules and lessons"""
        course = self.get_object()
        modules = course.modules.all()
        serializer = ModuleSerializer(modules, many=True)
        return Response(serializer.data)


class InstructorCourseViewSet(viewsets.ModelViewSet):
    """Instructor course management"""
    permission_classes = (IsAuthenticated, IsInstructor)
    filter_backends = (SearchFilter, OrderingFilter)
    search_fields = ('title',)
    ordering_fields = ('created_at', 'title')

    def get_queryset(self):
        """Return only courses taught by current user"""
        return Course.objects.filter(instructor=self.request.user)

    def get_serializer_class(self):
        if self.action in ['list']:
            return CourseListSerializer
        elif self.action == 'retrieve':
            return CourseDetailSerializer
        return CourseCreateUpdateSerializer

    def perform_create(self, serializer):
        """Set the instructor to current user"""
        serializer.save(instructor=self.request.user)


class InstructorModuleViewSet(viewsets.ModelViewSet):
    """Instructor module management"""
    serializer_class = ModuleSerializer
    permission_classes = (IsAuthenticated, IsInstructor, IsCourseInstructor)

    def get_queryset(self):
        """Return modules for instructor's courses"""
        course_id = self.kwargs.get('course_id')
        return Module.objects.filter(
            course_id=course_id,
            course__instructor=self.request.user
        )

    def perform_create(self, serializer):
        """Set the course from URL"""
        course_id = self.kwargs.get('course_id')
        serializer.save(course_id=course_id)


class InstructorLessonViewSet(viewsets.ModelViewSet):
    """Instructor lesson management"""
    serializer_class = LessonSerializer
    permission_classes = (IsAuthenticated, IsInstructor, IsCourseInstructor)

    def get_queryset(self):
        """Return lessons for instructor's courses"""
        course_id = self.kwargs.get('course_id')
        module_id = self.request.query_params.get('module_id')

        queryset = Lesson.objects.filter(
            module__course_id=course_id,
            module__course__instructor=self.request.user
        )

        if module_id:
            queryset = queryset.filter(module_id=module_id)

        return queryset

    def perform_create(self, serializer):
        """Create lesson for specified module"""
        serializer.save()


class LessonDetailView(generics.RetrieveAPIView):
    """Get lesson details"""
    queryset = Lesson.objects.all()
    serializer_class = LessonSerializer
    permission_classes = (IsAuthenticatedOrReadOnly,)

    def get_queryset(self):
        """Filter based on enrollment or preview status"""
        user = self.request.user

        if not user.is_authenticated:
            return Lesson.objects.filter(is_preview=True)

        # Allow access if enrolled or lesson is preview
        from learning.models import Enrollment

        enrolled_courses = Enrollment.objects.filter(
            user=user,
            is_active=True
        ).values_list('course_id', flat=True)

        return Lesson.objects.filter(
            models.Q(module__course_id__in=enrolled_courses) |
            models.Q(is_preview=True)
        )


class AdminCourseViewSet(viewsets.ModelViewSet):
    """Admin course management"""
    queryset = Course.objects.all()
    permission_classes = (IsAdmin,)
    filter_backends = (DjangoFilterBackend, SearchFilter, OrderingFilter)
    filterset_fields = ('category', 'level', 'is_published', 'instructor')
    search_fields = ('title', 'instructor__email')
    ordering_fields = ('created_at', 'title')

    def get_serializer_class(self):
        if self.action == 'retrieve':
            return CourseDetailSerializer
        return CourseListSerializer

    @action(detail=True, methods=['patch'])
    def toggle_published(self, request, pk=None):
        """Toggle course published status"""
        course = self.get_object()
        course.is_published = not course.is_published
        course.save()

        return Response({
            'message': f"Course {'published' if course.is_published else 'unpublished'}",
            'is_published': course.is_published
        })


from django.db import models
