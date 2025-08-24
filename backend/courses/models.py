from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator


class University(models.Model):
    name = models.CharField(max_length=200)
    description = models.TextField()
    logo_url = models.URLField(blank=True)
    website = models.URLField(blank=True)
    established_year = models.IntegerField(
        validators=[MinValueValidator(1800), MaxValueValidator(2024)],
        blank=True,
        null=True
    )
    location = models.CharField(max_length=100, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name_plural = "Universities"

    def __str__(self):
        return self.name


class Faculty(models.Model):
    name = models.CharField(max_length=100)
    title = models.CharField(max_length=200)
    bio = models.TextField()
    image_url = models.URLField(blank=True)
    university = models.ForeignKey(University, on_delete=models.CASCADE, related_name='faculty')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name_plural = "Faculty"

    def __str__(self):
        return f"{self.name} - {self.title}"


class Course(models.Model):
    DIFFICULTY_CHOICES = [
        ('beginner', 'Beginner'),
        ('intermediate', 'Intermediate'),
        ('advanced', 'Advanced'),
    ]

    MODE_CHOICES = [
        ('online', 'Online'),
        ('offline', 'Offline'),
        ('hybrid', 'Hybrid'),
    ]

    title = models.CharField(max_length=200)
    description = models.TextField()
    university = models.ForeignKey(University, on_delete=models.CASCADE, related_name='courses')
    duration = models.CharField(max_length=50)  # e.g., "8 weeks", "3 months"
    mode = models.CharField(max_length=20, choices=MODE_CHOICES, default='online')
    fee = models.DecimalField(max_digits=10, decimal_places=2)
    difficulty = models.CharField(max_length=20, choices=DIFFICULTY_CHOICES, default='beginner')
    syllabus = models.JSONField(default=dict)  # Store syllabus as JSON
    banner_image_url = models.URLField(blank=True)
    faculty = models.ManyToManyField(Faculty, blank=True, related_name='courses')
    rating = models.DecimalField(max_digits=3, decimal_places=2, default=0.0)
    students_enrolled = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.title} - {self.university.name}"

    class Meta:
        ordering = ['-created_at']


class Testimonial(models.Model):
    student_name = models.CharField(max_length=100)
    student_image_url = models.URLField(blank=True)
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='testimonials')
    content = models.TextField()
    rating = models.IntegerField(validators=[MinValueValidator(1), MaxValueValidator(5)])
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.student_name} - {self.course.title}"

    class Meta:
        ordering = ['-created_at']