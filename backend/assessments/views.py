from rest_framework import viewsets, generics, status
from rest_framework.decorators import api_view, permission_classes, action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.shortcuts import get_object_or_404
from django.utils import timezone

from .models import Quiz, Question, Option, QuizAttempt, QuizAnswer
from courses.models import Course
from learning.models import Enrollment
from .serializers import (
    QuizSerializer,
    QuizListSerializer,
    QuizTakingSerializer,
    QuizAttemptSubmissionSerializer,
    QuizAttemptSerializer,
    QuizAttemptListSerializer,
    QuestionSerializer,
    OptionSerializer
)
from core.permissions import IsInstructor, IsCourseInstructor


class QuizViewSet(viewsets.ReadOnlyModelViewSet):
    """Public quiz listing for a course"""
    permission_classes = (IsAuthenticated,)

    def get_queryset(self):
        """Return published quizzes for courses user is enrolled in"""
        course_id = self.request.query_params.get('course_id')

        queryset = Quiz.objects.filter(is_published=True)

        if course_id:
            # Check enrollment
            is_enrolled = Enrollment.objects.filter(
                user=self.request.user,
                course_id=course_id,
                is_active=True
            ).exists()

            if not is_enrolled:
                return Quiz.objects.none()

            queryset = queryset.filter(course_id=course_id)

        return queryset

    def get_serializer_class(self):
        if self.action == 'retrieve':
            return QuizTakingSerializer
        return QuizListSerializer


class QuizAttemptViewSet(viewsets.ReadOnlyModelViewSet):
    """View quiz attempts"""
    serializer_class = QuizAttemptListSerializer
    permission_classes = (IsAuthenticated,)

    def get_queryset(self):
        """Return attempts for current user"""
        quiz_id = self.request.query_params.get('quiz_id')

        queryset = QuizAttempt.objects.filter(user=self.request.user)

        if quiz_id:
            queryset = queryset.filter(quiz_id=quiz_id)

        return queryset

    def get_serializer_class(self):
        if self.action == 'retrieve':
            return QuizAttemptSerializer
        return QuizAttemptListSerializer


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def submit_quiz(request):
    """Submit quiz answers and calculate score"""
    serializer = QuizAttemptSubmissionSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)

    quiz_id = serializer.validated_data['quiz_id']
    answers_data = serializer.validated_data['answers']

    quiz = get_object_or_404(Quiz, id=quiz_id, is_published=True)

    # Check enrollment
    enrollment = Enrollment.objects.filter(
        user=request.user,
        course=quiz.course,
        is_active=True
    ).first()

    if not enrollment:
        return Response(
            {'error': 'You must be enrolled in this course to take quizzes'},
            status=status.HTTP_403_FORBIDDEN
        )

    # Create quiz attempt
    attempt = QuizAttempt.objects.create(
        quiz=quiz,
        user=request.user
    )

    # Process answers
    for answer_data in answers_data:
        question = get_object_or_404(
            Question,
            id=answer_data['question_id'],
            quiz=quiz
        )

        # Create quiz answer
        quiz_answer = QuizAnswer.objects.create(
            attempt=attempt,
            question=question
        )

        # Add selected options
        selected_options = Option.objects.filter(
            id__in=answer_data['selected_option_ids'],
            question=question
        )
        quiz_answer.selected_options.set(selected_options)

        # Check correctness
        quiz_answer.check_correctness()

    # Calculate score and complete attempt
    attempt.calculate_score()
    attempt.completed_at = timezone.now()
    attempt.save()

    return Response(
        QuizAttemptSerializer(attempt).data,
        status=status.HTTP_201_CREATED
    )


class InstructorQuizViewSet(viewsets.ModelViewSet):
    """Instructor quiz management"""
    serializer_class = QuizSerializer
    permission_classes = (IsAuthenticated, IsInstructor)

    def get_queryset(self):
        """Return quizzes for instructor's courses"""
        course_id = self.request.query_params.get('course_id')

        queryset = Quiz.objects.filter(course__instructor=self.request.user)

        if course_id:
            queryset = queryset.filter(course_id=course_id)

        return queryset

    def get_serializer_class(self):
        if self.action == 'retrieve':
            return QuizSerializer
        return QuizListSerializer


class InstructorQuestionViewSet(viewsets.ModelViewSet):
    """Instructor question management"""
    serializer_class = QuestionSerializer
    permission_classes = (IsAuthenticated, IsInstructor)

    def get_queryset(self):
        """Return questions for instructor's quizzes"""
        quiz_id = self.kwargs.get('quiz_id')

        return Question.objects.filter(
            quiz_id=quiz_id,
            quiz__course__instructor=self.request.user
        )

    def perform_create(self, serializer):
        """Create question for specified quiz"""
        quiz_id = self.kwargs.get('quiz_id')
        serializer.save(quiz_id=quiz_id)


class InstructorOptionViewSet(viewsets.ModelViewSet):
    """Instructor option management"""
    serializer_class = OptionSerializer
    permission_classes = (IsAuthenticated, IsInstructor)

    def get_queryset(self):
        """Return options for instructor's questions"""
        question_id = self.kwargs.get('question_id')

        return Option.objects.filter(
            question_id=question_id,
            question__quiz__course__instructor=self.request.user
        )

    def perform_create(self, serializer):
        """Create option for specified question"""
        question_id = self.kwargs.get('question_id')
        serializer.save(question_id=question_id)
