from rest_framework import serializers
from .models import Enrollment, LessonProgress, CourseProgress
from courses.serializers import CourseListSerializer
from courses.models import Lesson


class EnrollmentSerializer(serializers.ModelSerializer):
    """Serializer for course enrollments"""
    course = CourseListSerializer(read_only=True)
    course_id = serializers.PrimaryKeyRelatedField(
        queryset=__import__('courses.models', fromlist=['Course']).Course.objects.all(),
        source='course',
        write_only=True
    )

    class Meta:
        model = Enrollment
        fields = ('id', 'user', 'course', 'course_id', 'created_at', 'is_active')
        read_only_fields = ('id', 'user', 'created_at')

    def validate(self, attrs):
        """Prevent duplicate enrollments"""
        user = self.context['request'].user
        course = attrs.get('course')

        if Enrollment.objects.filter(user=user, course=course).exists():
            raise serializers.ValidationError("You are already enrolled in this course.")

        return attrs

    def create(self, validated_data):
        validated_data['user'] = self.context['request'].user
        return super().create(validated_data)


class LessonProgressSerializer(serializers.ModelSerializer):
    """Serializer for lesson progress"""
    lesson_title = serializers.CharField(source='lesson.title', read_only=True)

    class Meta:
        model = LessonProgress
        fields = (
            'id', 'user', 'lesson', 'lesson_title',
            'is_completed', 'completed_at', 'created_at', 'updated_at'
        )
        read_only_fields = ('id', 'user', 'created_at', 'updated_at', 'completed_at')


class LessonProgressUpdateSerializer(serializers.Serializer):
    """Serializer for marking lessons complete"""
    lesson_id = serializers.IntegerField()
    is_completed = serializers.BooleanField(default=True)

    def validate_lesson_id(self, value):
        """Ensure lesson exists"""
        if not Lesson.objects.filter(id=value).exists():
            raise serializers.ValidationError("Lesson not found.")
        return value


class CourseProgressSerializer(serializers.ModelSerializer):
    """Serializer for course progress"""
    course = CourseListSerializer(read_only=True)
    last_accessed_lesson_title = serializers.CharField(
        source='last_accessed_lesson.title',
        read_only=True,
        allow_null=True
    )

    class Meta:
        model = CourseProgress
        fields = (
            'id', 'user', 'course', 'progress_percent',
            'last_accessed_lesson', 'last_accessed_lesson_title',
            'created_at', 'updated_at'
        )
        read_only_fields = (
            'id', 'user', 'progress_percent', 'created_at', 'updated_at'
        )
