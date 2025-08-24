const API_BASE = 'http://localhost:8000/api';

export const api = {
  // Universities
  getUniversities: async () => {
    const response = await fetch(`${API_BASE}/universities/`);
    return response.json();
  },

  getUniversity: async (id: string) => {
    const response = await fetch(`${API_BASE}/universities/${id}/`);
    return response.json();
  },

  // Courses
  getCourses: async (page = 1) => {
    const response = await fetch(`${API_BASE}/courses/?page=${page}`);
    return response.json();
  },

  getCourse: async (id: string) => {
    const response = await fetch(`${API_BASE}/courses/${id}/`);
    return response.json();
  },

  getFeaturedCourses: async () => {
    const response = await fetch(`${API_BASE}/courses/featured/`);
    return response.json();
  },

  searchCourses: async (filters: any) => {
    const params = new URLSearchParams();
    Object.entries(filters).forEach(([key, value]) => {
      if (value) {
        params.append(key, value as string);
      }
    });
    
    const response = await fetch(`${API_BASE}/courses/search/?${params}`);
    return response.json();
  },

  // Testimonials
  getTestimonials: async () => {
    const response = await fetch(`${API_BASE}/testimonials/`);
    return response.json();
  },

  getFeaturedTestimonials: async () => {
    const response = await fetch(`${API_BASE}/testimonials/featured/`);
    return response.json();
  },
};