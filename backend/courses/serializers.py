from rest_framework import serializers
from .models import University, Course, Faculty, Testimonial


class UniversitySerializer(serializers.ModelSerializer):
    courses_count = serializers.SerializerMethodField()

    class Meta:
        model = University
        fields = ['id', 'name', 'description', 'logo_url', 'website', 
                 'established_year', 'location', 'courses_count', 'created_at']

    def get_courses_count(self, obj):
        return obj.courses.count()


class FacultySerializer(serializers.ModelSerializer):
    university_name = serializers.CharField(source='university.name', read_only=True)

    class Meta:
        model = Faculty
        fields = ['id', 'name', 'title', 'bio', 'image_url', 'university_name']


class TestimonialSerializer(serializers.ModelSerializer):
    course_title = serializers.CharField(source='course.title', read_only=True)

    class Meta:
        model = Testimonial
        fields = ['id', 'student_name', 'student_image_url', 'content', 
                 'rating', 'course_title', 'created_at']


class CourseListSerializer(serializers.ModelSerializer):
    university_name = serializers.CharField(source='university.name', read_only=True)
    university_logo = serializers.CharField(source='university.logo_url', read_only=True)

    class Meta:
        model = Course
        fields = ['id', 'title', 'description', 'university_name', 'university_logo',
                 'duration', 'mode', 'fee', 'difficulty', 'banner_image_url', 
                 'rating', 'students_enrolled']


class CourseDetailSerializer(serializers.ModelSerializer):
    university = UniversitySerializer(read_only=True)
    faculty = FacultySerializer(many=True, read_only=True)
    testimonials = TestimonialSerializer(many=True, read_only=True)

    class Meta:
        model = Course
        fields = ['id', 'title', 'description', 'university', 'duration', 'mode', 
                 'fee', 'difficulty', 'syllabus', 'banner_image_url', 'faculty',
                 'rating', 'students_enrolled', 'testimonials', 'created_at']