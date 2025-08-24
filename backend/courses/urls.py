from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import UniversityViewSet, CourseViewSet, FacultyViewSet, TestimonialViewSet

router = DefaultRouter()
router.register(r'universities', UniversityViewSet)
router.register(r'courses', CourseViewSet)
router.register(r'faculty', FacultyViewSet)
router.register(r'testimonials', TestimonialViewSet)

urlpatterns = [
    path('', include(router.urls)),
]