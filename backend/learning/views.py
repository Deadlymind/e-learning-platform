from rest_framework import viewsets, generics, status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.shortcuts import get_object_or_404
from django.utils import timezone

from .models import Enrollment, LessonProgress, CourseProgress
from courses.models import Course, Lesson
from .serializers import (
    EnrollmentSerializer,
    LessonProgressSerializer,
    LessonProgressUpdateSerializer,
    CourseProgressSerializer
)


class EnrollmentViewSet(viewsets.ModelViewSet):
    """Manage user enrollments"""
    serializer_class = EnrollmentSerializer
    permission_classes = (IsAuthenticated,)

    def get_queryset(self):
        """Return enrollments for current user"""
        return Enrollment.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        """Create enrollment and course progress record"""
        enrollment = serializer.save(user=self.request.user)

        # Create course progress record
        CourseProgress.objects.get_or_create(
            user=self.request.user,
            course=enrollment.course
        )


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def complete_lesson(request):
    """Mark a lesson as complete"""
    serializer = LessonProgressUpdateSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)

    lesson_id = serializer.validated_data['lesson_id']
    is_completed = serializer.validated_data['is_completed']

    lesson = get_object_or_404(Lesson, id=lesson_id)

    # Check if user is enrolled in the course
    enrollment = Enrollment.objects.filter(
        user=request.user,
        course=lesson.module.course,
        is_active=True
    ).first()

    if not enrollment:
        return Response(
            {'error': 'You must be enrolled in this course to mark lessons as complete'},
            status=status.HTTP_403_FORBIDDEN
        )

    # Create or update lesson progress
    lesson_progress, created = LessonProgress.objects.get_or_create(
        user=request.user,
        lesson=lesson
    )

    lesson_progress.is_completed = is_completed
    if is_completed and not lesson_progress.completed_at:
        lesson_progress.completed_at = timezone.now()
    elif not is_completed:
        lesson_progress.completed_at = None

    lesson_progress.save()

    # Update course progress
    course_progress, created = CourseProgress.objects.get_or_create(
        user=request.user,
        course=lesson.module.course
    )
    course_progress.last_accessed_lesson = lesson
    course_progress.update_progress()

    return Response({
        'message': 'Lesson progress updated',
        'lesson_progress': LessonProgressSerializer(lesson_progress).data,
        'course_progress': CourseProgressSerializer(course_progress).data
    })


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def course_progress(request, course_id):
    """Get course progress for current user"""
    course = get_object_or_404(Course, id=course_id)

    # Check enrollment
    enrollment = Enrollment.objects.filter(
        user=request.user,
        course=course,
        is_active=True
    ).first()

    if not enrollment:
        return Response(
            {'error': 'You must be enrolled in this course'},
            status=status.HTTP_403_FORBIDDEN
        )

    # Get or create course progress
    progress, created = CourseProgress.objects.get_or_create(
        user=request.user,
        course=course
    )

    if created:
        progress.update_progress()

    # Get lesson progress
    lesson_progress = LessonProgress.objects.filter(
        user=request.user,
        lesson__module__course=course
    )

    return Response({
        'course_progress': CourseProgressSerializer(progress).data,
        'lesson_progress': LessonProgressSerializer(lesson_progress, many=True).data
    })
