from rest_framework import viewsets, filters
from rest_framework.decorators import action
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend
from django.db.models import Q
from .models import University, Course, Faculty, Testimonial
from .serializers import (
    UniversitySerializer, CourseListSerializer, CourseDetailSerializer,
    FacultySerializer, TestimonialSerializer
)


class UniversityViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = University.objects.all()
    serializer_class = UniversitySerializer
    filter_backends = [filters.SearchFilter]
    search_fields = ['name', 'description', 'location']


class CourseViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Course.objects.select_related('university').prefetch_related('faculty', 'testimonials')
    filter_backends = [DjangoFilterBackend, filters.SearchFilter]
    filterset_fields = ['university', 'mode', 'difficulty']
    search_fields = ['title', 'description', 'university__name']

    def get_serializer_class(self):
        if self.action == 'retrieve':
            return CourseDetailSerializer
        return CourseListSerializer

    @action(detail=False, methods=['get'])
    def featured(self, request):
        """Get featured courses (highest rated)"""
        featured_courses = Course.objects.select_related('university').order_by('-rating')[:6]
        serializer = self.get_serializer(featured_courses, many=True)
        return Response(serializer.data)

    @action(detail=False, methods=['get'])
    def search(self, request):
        """Advanced search with multiple filters"""
        queryset = self.get_queryset()
        
        # Search query
        search_query = request.query_params.get('q', '')
        if search_query:
            queryset = queryset.filter(
                Q(title__icontains=search_query) |
                Q(description__icontains=search_query) |
                Q(university__name__icontains=search_query)
            )
        
        # Filter by university
        university = request.query_params.get('university', '')
        if university:
            queryset = queryset.filter(university__id=university)
        
        # Filter by mode
        mode = request.query_params.get('mode', '')
        if mode:
            queryset = queryset.filter(mode=mode)
        
        # Filter by difficulty
        difficulty = request.query_params.get('difficulty', '')
        if difficulty:
            queryset = queryset.filter(difficulty=difficulty)
        
        # Filter by price range
        min_fee = request.query_params.get('min_fee', '')
        max_fee = request.query_params.get('max_fee', '')
        if min_fee:
            queryset = queryset.filter(fee__gte=min_fee)
        if max_fee:
            queryset = queryset.filter(fee__lte=max_fee)
        
        page = self.paginate_queryset(queryset)
        if page is not None:
            serializer = self.get_serializer(page, many=True)
            return self.get_paginated_response(serializer.data)
        
        serializer = self.get_serializer(queryset, many=True)
        return Response(serializer.data)


class FacultyViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Faculty.objects.select_related('university')
    serializer_class = FacultySerializer


class TestimonialViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Testimonial.objects.select_related('course', 'course__university')
    serializer_class = TestimonialSerializer

    @action(detail=False, methods=['get'])
    def featured(self, request):
        """Get featured testimonials (highest rated)"""
        featured_testimonials = Testimonial.objects.select_related('course').order_by('-rating')[:6]
        serializer = self.get_serializer(featured_testimonials, many=True)
        return Response(serializer.data)