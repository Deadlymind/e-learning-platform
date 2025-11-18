from django.db import models
from django.conf import settings
from courses.models import Course


class Quiz(models.Model):
    """Quiz for courses"""
    course = models.ForeignKey(
        Course,
        on_delete=models.CASCADE,
        related_name='quizzes'
    )
    title = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    is_published = models.BooleanField(default=False)
    passing_score = models.PositiveIntegerField(
        default=70,
        help_text='Minimum score to pass (percentage)'
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'quizzes'
        verbose_name_plural = 'Quizzes'
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.course.title} - {self.title}"

    @property
    def total_questions(self):
        return self.questions.count()


class Question(models.Model):
    """Questions within a quiz"""

    class QuestionType(models.TextChoices):
        SINGLE_CHOICE = 'SINGLE_CHOICE', 'Single Choice'
        MULTIPLE_CHOICE = 'MULTIPLE_CHOICE', 'Multiple Choice'

    quiz = models.ForeignKey(
        Quiz,
        on_delete=models.CASCADE,
        related_name='questions'
    )
    text = models.TextField()
    question_type = models.CharField(
        max_length=20,
        choices=QuestionType.choices,
        default=QuestionType.SINGLE_CHOICE
    )
    order = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'questions'
        ordering = ['order', 'created_at']

    def __str__(self):
        return f"{self.quiz.title} - Question {self.order}"

    @property
    def correct_options(self):
        return self.options.filter(is_correct=True)


class Option(models.Model):
    """Answer options for questions"""
    question = models.ForeignKey(
        Question,
        on_delete=models.CASCADE,
        related_name='options'
    )
    text = models.CharField(max_length=500)
    is_correct = models.BooleanField(default=False)
    order = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'options'
        ordering = ['order', 'created_at']

    def __str__(self):
        return f"{self.question.text[:50]}... - {self.text[:30]}"


class QuizAttempt(models.Model):
    """Student attempts at quizzes"""
    quiz = models.ForeignKey(
        Quiz,
        on_delete=models.CASCADE,
        related_name='attempts'
    )
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='quiz_attempts'
    )
    score = models.FloatField(default=0.0, help_text='Score as percentage')
    total_questions = models.PositiveIntegerField(default=0)
    correct_answers = models.PositiveIntegerField(default=0)
    started_at = models.DateTimeField(auto_now_add=True)
    completed_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        db_table = 'quiz_attempts'
        ordering = ['-started_at']
        indexes = [
            models.Index(fields=['user', 'quiz']),
        ]

    def __str__(self):
        return f"{self.user.email} - {self.quiz.title} ({self.score}%)"

    @property
    def is_passed(self):
        return self.score >= self.quiz.passing_score

    def calculate_score(self):
        """Calculate the score based on answers"""
        total = self.answers.count()
        if total == 0:
            self.score = 0.0
            self.correct_answers = 0
        else:
            correct = sum(1 for answer in self.answers.all() if answer.is_correct)
            self.correct_answers = correct
            self.score = (correct / total) * 100

        self.total_questions = total
        self.save()


class QuizAnswer(models.Model):
    """Individual answers in a quiz attempt"""
    attempt = models.ForeignKey(
        QuizAttempt,
        on_delete=models.CASCADE,
        related_name='answers'
    )
    question = models.ForeignKey(
        Question,
        on_delete=models.CASCADE,
        related_name='answers'
    )
    selected_options = models.ManyToManyField(
        Option,
        related_name='selected_in_answers'
    )
    is_correct = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'quiz_answers'
        unique_together = [['attempt', 'question']]

    def __str__(self):
        return f"Answer to {self.question.text[:50]} - {'Correct' if self.is_correct else 'Incorrect'}"

    def check_correctness(self):
        """Check if the selected options are correct"""
        correct_option_ids = set(
            self.question.correct_options.values_list('id', flat=True)
        )
        selected_option_ids = set(
            self.selected_options.values_list('id', flat=True)
        )

        self.is_correct = correct_option_ids == selected_option_ids
        self.save()
