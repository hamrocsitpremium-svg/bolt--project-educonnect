import requests
from bs4 import BeautifulSoup
from django.core.management.base import BaseCommand
from courses.models import University, Course, Faculty
import random
import time


class Command(BaseCommand):
    help = 'Scrape course data and populate the database'

    def add_arguments(self, parser):
        parser.add_argument('--create-sample', action='store_true', help='Create sample data instead of scraping')

    def handle(self, *args, **options):
        if options['create_sample']:
            self.create_sample_data()
        else:
            self.scrape_course_data()

    def create_sample_data(self):
        """Create sample data for demonstration"""
        self.stdout.write('Creating sample data...')
        
        # Sample universities
        universities_data = [
            {
                'name': 'Stanford University',
                'description': 'Stanford University is a private research university in Stanford, California. It has been among the top fundraising institutions in the country every year since 1992.',
                'logo_url': 'https://images.pexels.com/photos/7516363/pexels-photo-7516363.jpeg?auto=compress&cs=tinysrgb&w=400',
                'website': 'https://stanford.edu',
                'established_year': 1885,
                'location': 'Stanford, California'
            },
            {
                'name': 'MIT',
                'description': 'The Massachusetts Institute of Technology is a private land-grant research university in Cambridge, Massachusetts.',
                'logo_url': 'https://images.pexels.com/photos/5212317/pexels-photo-5212317.jpeg?auto=compress&cs=tinysrgb&w=400',
                'website': 'https://mit.edu',
                'established_year': 1861,
                'location': 'Cambridge, Massachusetts'
            },
            {
                'name': 'Harvard University',
                'description': 'Harvard University is a private Ivy League research university in Cambridge, Massachusetts.',
                'logo_url': 'https://images.pexels.com/photos/5676744/pexels-photo-5676744.jpeg?auto=compress&cs=tinysrgb&w=400',
                'website': 'https://harvard.edu',
                'established_year': 1636,
                'location': 'Cambridge, Massachusetts'
            },
            {
                'name': 'University of California, Berkeley',
                'description': 'UC Berkeley is a public land-grant research university in Berkeley, California.',
                'logo_url': 'https://images.pexels.com/photos/5940721/pexels-photo-5940721.jpeg?auto=compress&cs=tinysrgb&w=400',
                'website': 'https://berkeley.edu',
                'established_year': 1868,
                'location': 'Berkeley, California'
            }
        ]

        for uni_data in universities_data:
            university, created = University.objects.get_or_create(
                name=uni_data['name'],
                defaults=uni_data
            )
            if created:
                self.stdout.write(f'Created university: {university.name}')

        # Sample courses
        courses_data = [
            {
                'title': 'Introduction to Computer Science',
                'description': 'Learn the fundamentals of computer science including programming, algorithms, and data structures.',
                'duration': '12 weeks',
                'mode': 'online',
                'fee': 299.00,
                'difficulty': 'beginner',
                'syllabus': {
                    'weeks': [
                        {'week': 1, 'topic': 'Introduction to Programming'},
                        {'week': 2, 'topic': 'Variables and Data Types'},
                        {'week': 3, 'topic': 'Control Structures'},
                        {'week': 4, 'topic': 'Functions and Methods'}
                    ]
                },
                'banner_image_url': 'https://images.pexels.com/photos/574071/pexels-photo-574071.jpeg?auto=compress&cs=tinysrgb&w=800',
                'rating': 4.5,
                'students_enrolled': 1200
            },
            {
                'title': 'Data Science Fundamentals',
                'description': 'Master data analysis, visualization, and machine learning techniques.',
                'duration': '16 weeks',
                'mode': 'hybrid',
                'fee': 499.00,
                'difficulty': 'intermediate',
                'syllabus': {
                    'weeks': [
                        {'week': 1, 'topic': 'Introduction to Data Science'},
                        {'week': 2, 'topic': 'Python for Data Analysis'},
                        {'week': 3, 'topic': 'Data Visualization'},
                        {'week': 4, 'topic': 'Statistical Analysis'}
                    ]
                },
                'banner_image_url': 'https://images.pexels.com/photos/590022/pexels-photo-590022.jpeg?auto=compress&cs=tinysrgb&w=800',
                'rating': 4.7,
                'students_enrolled': 850
            },
            {
                'title': 'Web Development Bootcamp',
                'description': 'Full-stack web development using modern technologies like React, Node.js, and MongoDB.',
                'duration': '20 weeks',
                'mode': 'online',
                'fee': 799.00,
                'difficulty': 'intermediate',
                'syllabus': {
                    'weeks': [
                        {'week': 1, 'topic': 'HTML & CSS Fundamentals'},
                        {'week': 2, 'topic': 'JavaScript Essentials'},
                        {'week': 3, 'topic': 'React Development'},
                        {'week': 4, 'topic': 'Backend with Node.js'}
                    ]
                },
                'banner_image_url': 'https://images.pexels.com/photos/11035380/pexels-photo-11035380.jpeg?auto=compress&cs=tinysrgb&w=800',
                'rating': 4.6,
                'students_enrolled': 2100
            },
            {
                'title': 'Machine Learning Specialization',
                'description': 'Advanced machine learning algorithms and their applications in real-world scenarios.',
                'duration': '24 weeks',
                'mode': 'online',
                'fee': 999.00,
                'difficulty': 'advanced',
                'syllabus': {
                    'weeks': [
                        {'week': 1, 'topic': 'Linear Regression'},
                        {'week': 2, 'topic': 'Classification Algorithms'},
                        {'week': 3, 'topic': 'Neural Networks'},
                        {'week': 4, 'topic': 'Deep Learning'}
                    ]
                },
                'banner_image_url': 'https://images.pexels.com/photos/8386440/pexels-photo-8386440.jpeg?auto=compress&cs=tinysrgb&w=800',
                'rating': 4.8,
                'students_enrolled': 650
            },
            {
                'title': 'Digital Marketing Mastery',
                'description': 'Comprehensive digital marketing course covering SEO, social media, and analytics.',
                'duration': '10 weeks',
                'mode': 'online',
                'fee': 399.00,
                'difficulty': 'beginner',
                'syllabus': {
                    'weeks': [
                        {'week': 1, 'topic': 'Digital Marketing Basics'},
                        {'week': 2, 'topic': 'SEO Fundamentals'},
                        {'week': 3, 'topic': 'Social Media Marketing'},
                        {'week': 4, 'topic': 'Google Analytics'}
                    ]
                },
                'banner_image_url': 'https://images.pexels.com/photos/265087/pexels-photo-265087.jpeg?auto=compress&cs=tinysrgb&w=800',
                'rating': 4.3,
                'students_enrolled': 980
            },
            {
                'title': 'Business Analytics',
                'description': 'Learn to make data-driven business decisions using statistical analysis and visualization.',
                'duration': '14 weeks',
                'mode': 'hybrid',
                'fee': 699.00,
                'difficulty': 'intermediate',
                'syllabus': {
                    'weeks': [
                        {'week': 1, 'topic': 'Business Intelligence'},
                        {'week': 2, 'topic': 'Data Mining'},
                        {'week': 3, 'topic': 'Predictive Analytics'},
                        {'week': 4, 'topic': 'Dashboard Creation'}
                    ]
                },
                'banner_image_url': 'https://images.pexels.com/photos/590016/pexels-photo-590016.jpeg?auto=compress&cs=tinysrgb&w=800',
                'rating': 4.4,
                'students_enrolled': 720
            }
        ]

        universities = list(University.objects.all())
        
        for course_data in courses_data:
            university = random.choice(universities)
            course, created = Course.objects.get_or_create(
                title=course_data['title'],
                university=university,
                defaults=course_data
            )
            if created:
                self.stdout.write(f'Created course: {course.title}')

        # Sample faculty
        faculty_data = [
            {
                'name': 'Dr. Sarah Johnson',
                'title': 'Professor of Computer Science',
                'bio': 'Dr. Johnson has over 15 years of experience in computer science education and research.',
                'image_url': 'https://images.pexels.com/photos/774909/pexels-photo-774909.jpeg?auto=compress&cs=tinysrgb&w=400'
            },
            {
                'name': 'Prof. Michael Chen',
                'title': 'Data Science Director',
                'bio': 'Prof. Chen is a leading expert in machine learning and artificial intelligence.',
                'image_url': 'https://images.pexels.com/photos/2379005/pexels-photo-2379005.jpeg?auto=compress&cs=tinysrgb&w=400'
            },
            {
                'name': 'Dr. Emily Rodriguez',
                'title': 'Associate Professor of Business',
                'bio': 'Dr. Rodriguez specializes in business analytics and digital transformation.',
                'image_url': 'https://images.pexels.com/photos/1181690/pexels-photo-1181690.jpeg?auto=compress&cs=tinysrgb&w=400'
            }
        ]

        for faculty_info in faculty_data:
            university = random.choice(universities)
            faculty, created = Faculty.objects.get_or_create(
                name=faculty_info['name'],
                university=university,
                defaults=faculty_info
            )
            if created:
                self.stdout.write(f'Created faculty: {faculty.name}')

        self.stdout.write(
            self.style.SUCCESS('Successfully created sample data!')
        )

    def scrape_course_data(self):
        """Placeholder for actual web scraping"""
        self.stdout.write('Web scraping functionality would be implemented here.')
        self.stdout.write('For now, use --create-sample to generate sample data.')