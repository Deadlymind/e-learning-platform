from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    QuizViewSet,
    QuizAttemptViewSet,
    submit_quiz,
    InstructorQuizViewSet,
    InstructorQuestionViewSet,
    InstructorOptionViewSet
)

router = DefaultRouter()
router.register(r'quizzes', QuizViewSet, basename='quiz')
router.register(r'quiz-attempts', QuizAttemptViewSet, basename='quiz-attempt')

instructor_router = DefaultRouter()
instructor_router.register(r'quizzes', InstructorQuizViewSet, basename='instructor-quiz')

urlpatterns = [
    path('', include(router.urls)),
    path('quizzes/submit/', submit_quiz, name='submit-quiz'),

    # Instructor endpoints
    path('instructor/', include(instructor_router.urls)),
    path('instructor/quizzes/<int:quiz_id>/questions/',
         InstructorQuestionViewSet.as_view({'get': 'list', 'post': 'create'}),
         name='instructor-question-list'),
    path('instructor/quizzes/<int:quiz_id>/questions/<int:pk>/',
         InstructorQuestionViewSet.as_view({'get': 'retrieve', 'put': 'update', 'patch': 'partial_update', 'delete': 'destroy'}),
         name='instructor-question-detail'),
    path('instructor/questions/<int:question_id>/options/',
         InstructorOptionViewSet.as_view({'get': 'list', 'post': 'create'}),
         name='instructor-option-list'),
    path('instructor/questions/<int:question_id>/options/<int:pk>/',
         InstructorOptionViewSet.as_view({'get': 'retrieve', 'put': 'update', 'patch': 'partial_update', 'delete': 'destroy'}),
         name='instructor-option-detail'),
]
