from django.db import models
from django.conf import settings
from courses.models import Course, Lesson


class Enrollment(models.Model):
    """Student enrollments in courses"""
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='enrollments'
    )
    course = models.ForeignKey(
        Course,
        on_delete=models.CASCADE,
        related_name='enrollments'
    )
    created_at = models.DateTimeField(auto_now_add=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        db_table = 'enrollments'
        unique_together = [['user', 'course']]
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['user', 'is_active']),
        ]

    def __str__(self):
        return f"{self.user.email} enrolled in {self.course.title}"


class LessonProgress(models.Model):
    """Track individual lesson completion"""
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='lesson_progress'
    )
    lesson = models.ForeignKey(
        Lesson,
        on_delete=models.CASCADE,
        related_name='progress_records'
    )
    is_completed = models.BooleanField(default=False)
    completed_at = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'lesson_progress'
        unique_together = [['user', 'lesson']]
        ordering = ['-updated_at']

    def __str__(self):
        status = 'completed' if self.is_completed else 'in progress'
        return f"{self.user.email} - {self.lesson.title} ({status})"


class CourseProgress(models.Model):
    """Aggregate course progress for each user"""
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='course_progress'
    )
    course = models.ForeignKey(
        Course,
        on_delete=models.CASCADE,
        related_name='progress_records'
    )
    progress_percent = models.FloatField(default=0.0)
    last_accessed_lesson = models.ForeignKey(
        Lesson,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='+'
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'course_progress'
        unique_together = [['user', 'course']]
        ordering = ['-updated_at']

    def __str__(self):
        return f"{self.user.email} - {self.course.title} ({self.progress_percent}%)"

    def update_progress(self):
        """Calculate and update progress percentage"""
        from django.db.models import Count, Q

        total_lessons = Lesson.objects.filter(
            module__course=self.course
        ).count()

        if total_lessons == 0:
            self.progress_percent = 0.0
        else:
            completed_lessons = LessonProgress.objects.filter(
                user=self.user,
                lesson__module__course=self.course,
                is_completed=True
            ).count()

            self.progress_percent = (completed_lessons / total_lessons) * 100

        self.save()
