from rest_framework import serializers
from .models import Category, Course, Module, Lesson
from users.serializers import InstructorSerializer


class CategorySerializer(serializers.ModelSerializer):
    """Serializer for course categories"""

    class Meta:
        model = Category
        fields = ('id', 'name', 'slug', 'description', 'created_at')
        read_only_fields = ('id', 'created_at')


class LessonSerializer(serializers.ModelSerializer):
    """Serializer for lessons"""

    class Meta:
        model = Lesson
        fields = (
            'id', 'module', 'title', 'content', 'video_url',
            'resources', 'order', 'is_preview', 'duration_minutes',
            'created_at', 'updated_at'
        )
        read_only_fields = ('id', 'created_at', 'updated_at')


class LessonListSerializer(serializers.ModelSerializer):
    """Minimal serializer for lesson lists"""

    class Meta:
        model = Lesson
        fields = ('id', 'title', 'order', 'is_preview', 'duration_minutes')


class ModuleSerializer(serializers.ModelSerializer):
    """Serializer for modules with lessons"""
    lessons = LessonListSerializer(many=True, read_only=True)

    class Meta:
        model = Module
        fields = (
            'id', 'course', 'title', 'description', 'order',
            'lessons', 'created_at', 'updated_at'
        )
        read_only_fields = ('id', 'created_at', 'updated_at')


class ModuleListSerializer(serializers.ModelSerializer):
    """Minimal serializer for module lists"""
    lesson_count = serializers.SerializerMethodField()

    class Meta:
        model = Module
        fields = ('id', 'title', 'description', 'order', 'lesson_count')

    def get_lesson_count(self, obj):
        return obj.lessons.count()


class CourseListSerializer(serializers.ModelSerializer):
    """Serializer for course lists (catalog view)"""
    category_name = serializers.CharField(source='category.name', read_only=True)
    instructor_name = serializers.SerializerMethodField()

    class Meta:
        model = Course
        fields = (
            'id', 'title', 'slug', 'short_description', 'thumbnail',
            'category_name', 'level', 'language', 'estimated_duration_minutes',
            'instructor_name', 'total_lessons', 'total_enrollments', 'created_at'
        )
        read_only_fields = ('id', 'slug', 'created_at')

    def get_instructor_name(self, obj):
        return f"{obj.instructor.first_name} {obj.instructor.last_name}".strip() or obj.instructor.email


class CourseDetailSerializer(serializers.ModelSerializer):
    """Detailed serializer for course detail view"""
    category = CategorySerializer(read_only=True)
    category_id = serializers.PrimaryKeyRelatedField(
        queryset=Category.objects.all(),
        source='category',
        write_only=True,
        required=False
    )
    instructor = InstructorSerializer(read_only=True)
    modules = ModuleListSerializer(many=True, read_only=True)
    total_lessons = serializers.IntegerField(read_only=True)
    total_enrollments = serializers.IntegerField(read_only=True)

    class Meta:
        model = Course
        fields = (
            'id', 'title', 'slug', 'short_description', 'long_description',
            'thumbnail', 'category', 'category_id', 'level', 'language',
            'estimated_duration_minutes', 'is_published', 'instructor',
            'modules', 'total_lessons', 'total_enrollments',
            'created_at', 'updated_at'
        )
        read_only_fields = ('id', 'slug', 'instructor', 'created_at', 'updated_at')


class CourseCreateUpdateSerializer(serializers.ModelSerializer):
    """Serializer for creating/updating courses"""

    class Meta:
        model = Course
        fields = (
            'id', 'title', 'short_description', 'long_description',
            'thumbnail', 'category', 'level', 'language',
            'estimated_duration_minutes', 'is_published'
        )
        read_only_fields = ('id',)
