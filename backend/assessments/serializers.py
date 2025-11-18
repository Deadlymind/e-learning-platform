from rest_framework import serializers
from .models import Quiz, Question, Option, QuizAttempt, QuizAnswer


class OptionSerializer(serializers.ModelSerializer):
    """Serializer for question options"""

    class Meta:
        model = Option
        fields = ('id', 'text', 'is_correct', 'order')
        read_only_fields = ('id',)


class OptionWithoutAnswerSerializer(serializers.ModelSerializer):
    """Serializer for options without showing correct answers"""

    class Meta:
        model = Option
        fields = ('id', 'text', 'order')


class QuestionSerializer(serializers.ModelSerializer):
    """Serializer for quiz questions with answers"""
    options = OptionSerializer(many=True, read_only=True)

    class Meta:
        model = Question
        fields = ('id', 'quiz', 'text', 'question_type', 'order', 'options')
        read_only_fields = ('id',)


class QuestionWithoutAnswersSerializer(serializers.ModelSerializer):
    """Serializer for quiz questions without showing correct answers"""
    options = OptionWithoutAnswerSerializer(many=True, read_only=True)

    class Meta:
        model = Question
        fields = ('id', 'text', 'question_type', 'order', 'options')


class QuizSerializer(serializers.ModelSerializer):
    """Serializer for quiz with questions"""
    questions = QuestionSerializer(many=True, read_only=True)
    total_questions = serializers.IntegerField(read_only=True)

    class Meta:
        model = Quiz
        fields = (
            'id', 'course', 'title', 'description', 'is_published',
            'passing_score', 'total_questions', 'questions',
            'created_at', 'updated_at'
        )
        read_only_fields = ('id', 'created_at', 'updated_at')


class QuizListSerializer(serializers.ModelSerializer):
    """Minimal serializer for quiz lists"""
    total_questions = serializers.IntegerField(read_only=True)
    course_title = serializers.CharField(source='course.title', read_only=True)

    class Meta:
        model = Quiz
        fields = (
            'id', 'title', 'description', 'course_title',
            'passing_score', 'total_questions', 'created_at'
        )


class QuizTakingSerializer(serializers.ModelSerializer):
    """Serializer for taking a quiz (no correct answers shown)"""
    questions = QuestionWithoutAnswersSerializer(many=True, read_only=True)
    total_questions = serializers.IntegerField(read_only=True)

    class Meta:
        model = Quiz
        fields = (
            'id', 'title', 'description', 'passing_score',
            'total_questions', 'questions'
        )


class QuizAnswerSubmissionSerializer(serializers.Serializer):
    """Serializer for submitting quiz answers"""
    question_id = serializers.IntegerField()
    selected_option_ids = serializers.ListField(
        child=serializers.IntegerField(),
        allow_empty=False
    )

    def validate_question_id(self, value):
        """Ensure question exists"""
        if not Question.objects.filter(id=value).exists():
            raise serializers.ValidationError("Question not found.")
        return value

    def validate_selected_option_ids(self, value):
        """Ensure options exist"""
        if not Option.objects.filter(id__in=value).count() == len(value):
            raise serializers.ValidationError("One or more options not found.")
        return value


class QuizAttemptSubmissionSerializer(serializers.Serializer):
    """Serializer for submitting an entire quiz attempt"""
    quiz_id = serializers.IntegerField()
    answers = QuizAnswerSubmissionSerializer(many=True)

    def validate_quiz_id(self, value):
        """Ensure quiz exists and is published"""
        try:
            quiz = Quiz.objects.get(id=value)
            if not quiz.is_published:
                raise serializers.ValidationError("This quiz is not available.")
        except Quiz.DoesNotExist:
            raise serializers.ValidationError("Quiz not found.")
        return value


class QuizAnswerDetailSerializer(serializers.ModelSerializer):
    """Serializer for quiz answers with correctness"""
    question = QuestionWithoutAnswersSerializer(read_only=True)
    selected_options = OptionSerializer(many=True, read_only=True)
    correct_options = serializers.SerializerMethodField()

    class Meta:
        model = QuizAnswer
        fields = (
            'id', 'question', 'selected_options', 'correct_options',
            'is_correct', 'created_at'
        )

    def get_correct_options(self, obj):
        """Return the correct options for this question"""
        return OptionSerializer(
            obj.question.correct_options,
            many=True
        ).data


class QuizAttemptSerializer(serializers.ModelSerializer):
    """Serializer for quiz attempts"""
    quiz = QuizListSerializer(read_only=True)
    answers = QuizAnswerDetailSerializer(many=True, read_only=True)
    is_passed = serializers.BooleanField(read_only=True)

    class Meta:
        model = QuizAttempt
        fields = (
            'id', 'quiz', 'user', 'score', 'total_questions',
            'correct_answers', 'is_passed', 'answers',
            'started_at', 'completed_at'
        )
        read_only_fields = (
            'id', 'user', 'score', 'total_questions', 'correct_answers',
            'started_at', 'completed_at'
        )


class QuizAttemptListSerializer(serializers.ModelSerializer):
    """Minimal serializer for quiz attempt lists"""
    quiz_title = serializers.CharField(source='quiz.title', read_only=True)
    is_passed = serializers.BooleanField(read_only=True)

    class Meta:
        model = QuizAttempt
        fields = (
            'id', 'quiz_title', 'score', 'total_questions',
            'correct_answers', 'is_passed', 'started_at', 'completed_at'
        )
