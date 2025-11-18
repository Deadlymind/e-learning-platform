from django.contrib import admin
from .models import Enrollment, LessonProgress, CourseProgress


@admin.register(Enrollment)
class EnrollmentAdmin(admin.ModelAdmin):
    list_display = ('user', 'course', 'is_active', 'created_at')
    list_filter = ('is_active', 'created_at')
    search_fields = ('user__email', 'course__title')
    raw_id_fields = ('user', 'course')


@admin.register(LessonProgress)
class LessonProgressAdmin(admin.ModelAdmin):
    list_display = ('user', 'lesson', 'is_completed', 'completed_at')
    list_filter = ('is_completed', 'completed_at')
    search_fields = ('user__email', 'lesson__title')
    raw_id_fields = ('user', 'lesson')


@admin.register(CourseProgress)
class CourseProgressAdmin(admin.ModelAdmin):
    list_display = ('user', 'course', 'progress_percent', 'updated_at')
    list_filter = ('updated_at',)
    search_fields = ('user__email', 'course__title')
    raw_id_fields = ('user', 'course', 'last_accessed_lesson')
    readonly_fields = ('progress_percent',)
