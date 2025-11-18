from django.contrib import admin
from .models import Quiz, Question, Option, QuizAttempt, QuizAnswer


class QuestionInline(admin.TabularInline):
    model = Question
    extra = 1
    fields = ('text', 'question_type', 'order')


class OptionInline(admin.TabularInline):
    model = Option
    extra = 2
    fields = ('text', 'is_correct', 'order')


@admin.register(Quiz)
class QuizAdmin(admin.ModelAdmin):
    list_display = ('title', 'course', 'is_published', 'passing_score', 'total_questions', 'created_at')
    list_filter = ('is_published', 'created_at')
    search_fields = ('title', 'course__title')
    raw_id_fields = ('course',)
    inlines = [QuestionInline]


@admin.register(Question)
class QuestionAdmin(admin.ModelAdmin):
    list_display = ('quiz', 'text_preview', 'question_type', 'order')
    list_filter = ('question_type', 'quiz')
    search_fields = ('text', 'quiz__title')
    inlines = [OptionInline]

    def text_preview(self, obj):
        return obj.text[:100] + '...' if len(obj.text) > 100 else obj.text
    text_preview.short_description = 'Question Text'


@admin.register(Option)
class OptionAdmin(admin.ModelAdmin):
    list_display = ('question', 'text', 'is_correct', 'order')
    list_filter = ('is_correct',)
    search_fields = ('text', 'question__text')


@admin.register(QuizAttempt)
class QuizAttemptAdmin(admin.ModelAdmin):
    list_display = ('user', 'quiz', 'score', 'correct_answers', 'total_questions', 'is_passed', 'started_at', 'completed_at')
    list_filter = ('completed_at', 'started_at')
    search_fields = ('user__email', 'quiz__title')
    raw_id_fields = ('user', 'quiz')
    readonly_fields = ('score', 'correct_answers', 'total_questions')


@admin.register(QuizAnswer)
class QuizAnswerAdmin(admin.ModelAdmin):
    list_display = ('attempt', 'question', 'is_correct', 'created_at')
    list_filter = ('is_correct', 'created_at')
    search_fields = ('attempt__user__email', 'question__text')
    raw_id_fields = ('attempt', 'question')
    filter_horizontal = ('selected_options',)
