from rest_framework import permissions


class IsStudent(permissions.BasePermission):
    """Permission check for student role"""

    def has_permission(self, request, view):
        return (
            request.user and
            request.user.is_authenticated and
            request.user.is_student
        )


class IsInstructor(permissions.BasePermission):
    """Permission check for instructor role"""

    def has_permission(self, request, view):
        return (
            request.user and
            request.user.is_authenticated and
            request.user.is_instructor
        )


class IsAdmin(permissions.BasePermission):
    """Permission check for admin role"""

    def has_permission(self, request, view):
        return (
            request.user and
            request.user.is_authenticated and
            request.user.is_admin_user
        )


class IsInstructorOrReadOnly(permissions.BasePermission):
    """Allow instructors to modify, others to read only"""

    def has_permission(self, request, view):
        if request.method in permissions.SAFE_METHODS:
            return True

        return (
            request.user and
            request.user.is_authenticated and
            request.user.is_instructor
        )


class IsOwnerOrReadOnly(permissions.BasePermission):
    """Object-level permission to only allow owners to edit"""

    def has_object_permission(self, request, view, obj):
        if request.method in permissions.SAFE_METHODS:
            return True

        # Check if obj has instructor attribute (for courses)
        if hasattr(obj, 'instructor'):
            return obj.instructor == request.user

        # Check if obj has user attribute (for enrollments, progress, etc.)
        if hasattr(obj, 'user'):
            return obj.user == request.user

        return False


class IsCourseInstructor(permissions.BasePermission):
    """Check if user is the instructor of the course"""

    def has_object_permission(self, request, view, obj):
        # For Course objects
        if hasattr(obj, 'instructor'):
            return obj.instructor == request.user

        # For Module, Lesson objects
        if hasattr(obj, 'course'):
            return obj.course.instructor == request.user

        # For Lesson (through module)
        if hasattr(obj, 'module'):
            return obj.module.course.instructor == request.user

        return False


class IsEnrolledInCourse(permissions.BasePermission):
    """Check if user is enrolled in a course"""

    def has_permission(self, request, view):
        if not request.user or not request.user.is_authenticated:
            return False

        # Get course_id from view kwargs or query params
        course_id = view.kwargs.get('course_id') or view.kwargs.get('pk')

        if not course_id:
            return True  # Let the view handle missing course_id

        from learning.models import Enrollment

        return Enrollment.objects.filter(
            user=request.user,
            course_id=course_id,
            is_active=True
        ).exists()
