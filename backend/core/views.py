from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from django.contrib.auth import get_user_model
from courses.models import Course
from learning.models import Enrollment
from assessments.models import QuizAttempt
from core.permissions import IsAdmin

User = get_user_model()


@api_view(['GET'])
@permission_classes([IsAdmin])
def admin_dashboard_stats(request):
    """Get high-level platform statistics for admin dashboard"""

    total_users = User.objects.count()
    total_students = User.objects.filter(role='STUDENT').count()
    total_instructors = User.objects.filter(role='INSTRUCTOR').count()
    total_courses = Course.objects.count()
    published_courses = Course.objects.filter(is_published=True).count()
    total_enrollments = Enrollment.objects.count()
    active_enrollments = Enrollment.objects.filter(is_active=True).count()
    total_quiz_attempts = QuizAttempt.objects.count()

    return Response({
        'users': {
            'total': total_users,
            'students': total_students,
            'instructors': total_instructors,
            'admins': User.objects.filter(role='ADMIN').count()
        },
        'courses': {
            'total': total_courses,
            'published': published_courses,
            'unpublished': total_courses - published_courses
        },
        'enrollments': {
            'total': total_enrollments,
            'active': active_enrollments
        },
        'quiz_attempts': total_quiz_attempts
    })
