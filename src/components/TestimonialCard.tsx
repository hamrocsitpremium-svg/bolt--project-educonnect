import React from 'react';
import { Star, Quote } from 'lucide-react';
import { Testimonial } from '../types';

interface TestimonialCardProps {
  testimonial: Testimonial;
}

const TestimonialCard: React.FC<TestimonialCardProps> = ({ testimonial }) => {
  const renderStars = (rating: number) => {
    return Array.from({ length: 5 }, (_, index) => (
      <Star
        key={index}
        className={`h-4 w-4 ${
          index < rating ? 'text-yellow-400 fill-current' : 'text-gray-300'
        }`}
      />
    ));
  };

  return (
    <div className="bg-white rounded-xl shadow-sm hover:shadow-lg transition-all duration-300 p-6 border border-gray-100">
      <div className="relative">
        <Quote className="h-8 w-8 text-blue-100 absolute -top-2 -left-2" />
        <p className="text-gray-700 mb-4 relative z-10 italic">
          "{testimonial.content}"
        </p>
      </div>

      <div className="flex items-center justify-between mb-3">
        <div className="flex items-center space-x-3">
          <img
            src={testimonial.student_image_url}
            alt={testimonial.student_name}
            className="w-12 h-12 rounded-full object-cover"
          />
          <div>
            <h4 className="font-semibold text-gray-900">{testimonial.student_name}</h4>
            <p className="text-sm text-gray-500">{testimonial.course_title}</p>
          </div>
        </div>
        <div className="flex items-center space-x-1">
          {renderStars(testimonial.rating)}
        </div>
      </div>
    </div>
  );
};

export default TestimonialCard;