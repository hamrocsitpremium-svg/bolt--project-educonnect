from django.core.management.base import BaseCommand
from courses.models import Course, Testimonial
import random


class Command(BaseCommand):
    help = 'Seed testimonials for courses'

    def handle(self, *args, **options):
        self.stdout.write('Creating sample testimonials...')
        
        testimonials_data = [
            {
                'student_name': 'Alex Thompson',
                'student_image_url': 'https://images.pexels.com/photos/220453/pexels-photo-220453.jpeg?auto=compress&cs=tinysrgb&w=400',
                'content': 'This course completely changed my career trajectory. The instructors were amazing and the content was very practical.',
                'rating': 5
            },
            {
                'student_name': 'Maria Garcia',
                'student_image_url': 'https://images.pexels.com/photos/774909/pexels-photo-774909.jpeg?auto=compress&cs=tinysrgb&w=400',
                'content': 'Excellent course structure and great support from the teaching team. Highly recommend!',
                'rating': 5
            },
            {
                'student_name': 'David Lee',
                'student_image_url': 'https://images.pexels.com/photos/2379005/pexels-photo-2379005.jpeg?auto=compress&cs=tinysrgb&w=400',
                'content': 'The hands-on projects really helped me understand the concepts better. Great value for money.',
                'rating': 4
            },
            {
                'student_name': 'Jennifer Kim',
                'student_image_url': 'https://images.pexels.com/photos/1181690/pexels-photo-1181690.jpeg?auto=compress&cs=tinysrgb&w=400',
                'content': 'Well-structured curriculum and excellent faculty. I feel confident in my new skills.',
                'rating': 5
            },
            {
                'student_name': 'Robert Wilson',
                'student_image_url': 'https://images.pexels.com/photos/2182970/pexels-photo-2182970.jpeg?auto=compress&cs=tinysrgb&w=400',
                'content': 'The course exceeded my expectations. Great balance of theory and practical applications.',
                'rating': 4
            },
            {
                'student_name': 'Lisa Anderson',
                'student_image_url': 'https://images.pexels.com/photos/1239291/pexels-photo-1239291.jpeg?auto=compress&cs=tinysrgb&w=400',
                'content': 'Fantastic learning experience with real-world projects and industry-relevant content.',
                'rating': 5
            }
        ]

        courses = list(Course.objects.all())
        
        for testimonial_data in testimonials_data:
            course = random.choice(courses)
            testimonial, created = Testimonial.objects.get_or_create(
                student_name=testimonial_data['student_name'],
                course=course,
                defaults=testimonial_data
            )
            if created:
                self.stdout.write(f'Created testimonial from {testimonial.student_name} for {course.title}')

        self.stdout.write(
            self.style.SUCCESS('Successfully created testimonials!')
        )