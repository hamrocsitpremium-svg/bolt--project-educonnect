from django.contrib import admin
from .models import University, Course, Faculty, Testimonial


@admin.register(University)
class UniversityAdmin(admin.ModelAdmin):
    list_display = ['name', 'location', 'established_year', 'created_at']
    list_filter = ['location', 'established_year']
    search_fields = ['name', 'description', 'location']
    readonly_fields = ['created_at', 'updated_at']


@admin.register(Faculty)
class FacultyAdmin(admin.ModelAdmin):
    list_display = ['name', 'title', 'university', 'created_at']
    list_filter = ['university', 'created_at']
    search_fields = ['name', 'title', 'bio']


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ['title', 'university', 'mode', 'difficulty', 'fee', 'rating', 'students_enrolled']
    list_filter = ['university', 'mode', 'difficulty', 'created_at']
    search_fields = ['title', 'description']
    readonly_fields = ['created_at', 'updated_at']
    filter_horizontal = ['faculty']


@admin.register(Testimonial)
class TestimonialAdmin(admin.ModelAdmin):
    list_display = ['student_name', 'course', 'rating', 'created_at']
    list_filter = ['rating', 'course__university', 'created_at']
    search_fields = ['student_name', 'content', 'course__title']