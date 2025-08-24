export interface University {
  id: number;
  name: string;
  description: string;
  logo_url: string;
  website: string;
  established_year: number;
  location: string;
  courses_count: number;
  created_at: string;
}

export interface Faculty {
  id: number;
  name: string;
  title: string;
  bio: string;
  image_url: string;
  university_name: string;
}

export interface Testimonial {
  id: number;
  student_name: string;
  student_image_url: string;
  content: string;
  rating: number;
  course_title: string;
  created_at: string;
}

export interface Course {
  id: number;
  title: string;
  description: string;
  university_name: string;
  university_logo: string;
  duration: string;
  mode: 'online' | 'offline' | 'hybrid';
  fee: string;
  difficulty: 'beginner' | 'intermediate' | 'advanced';
  banner_image_url: string;
  rating: number;
  students_enrolled: number;
}

export interface CourseDetail extends Course {
  university: University;
  faculty: Faculty[];
  testimonials: Testimonial[];
  syllabus: {
    weeks: Array<{
      week: number;
      topic: string;
    }>;
  };
  created_at: string;
}

export interface SearchFilters {
  q?: string;
  university?: string;
  mode?: string;
  difficulty?: string;
  min_fee?: string;
  max_fee?: string;
}