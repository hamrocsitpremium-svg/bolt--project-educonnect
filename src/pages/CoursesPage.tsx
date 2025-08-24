import React, { useState, useEffect } from 'react';
import { Search } from 'lucide-react';
import CourseCard from '../components/CourseCard';
import SearchFilters from '../components/SearchFilters';
import { Course, University, SearchFilters as SearchFiltersType } from '../types';
import { api } from '../services/api';

const CoursesPage: React.FC = () => {
  const [courses, setCourses] = useState<Course[]>([]);
  const [universities, setUniversities] = useState<University[]>([]);
  const [filters, setFilters] = useState<SearchFiltersType>({});
  const [searchQuery, setSearchQuery] = useState('');
  const [loading, setLoading] = useState(false);
  const [hasNextPage, setHasNextPage] = useState(false);
  const [currentPage, setCurrentPage] = useState(1);
  const [isFiltersOpen, setIsFiltersOpen] = useState(false);

  useEffect(() => {
    fetchUniversities();
    handleSearch();
  }, []);

  useEffect(() => {
    handleSearch();
  }, [filters]);

  const fetchUniversities = async () => {
    try {
      const response = await api.getUniversities();
      setUniversities(response.results || response);
    } catch (error) {
      console.error('Error fetching universities:', error);
    }
  };

  const handleSearch = async (page = 1, append = false) => {
    setLoading(true);
    try {
      const searchFilters = {
        ...filters,
        q: searchQuery,
      };

      const response = await api.searchCourses({
        ...searchFilters,
        page,
      });

      if (append) {
        setCourses(prev => [...prev, ...(response.results || [])]);
      } else {
        setCourses(response.results || []);
      }
      
      setHasNextPage(!!response.next);
      setCurrentPage(page);
    } catch (error) {
      console.error('Error searching courses:', error);
    } finally {
      setLoading(false);
    }
  };

  const handleSearchSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    handleSearch();
  };

  const loadMore = () => {
    if (hasNextPage && !loading) {
      handleSearch(currentPage + 1, true);
    }
  };

  return (
    <div className="min-h-screen bg-gray-50">
      {/* Header */}
      <div className="bg-white border-b border-gray-200">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
          <h1 className="text-3xl font-bold text-gray-900 mb-4">Browse Courses</h1>
          <p className="text-lg text-gray-600 mb-6">
            Discover courses from top universities and institutions worldwide
          </p>

          {/* Search Bar */}
          <form onSubmit={handleSearchSubmit} className="max-w-2xl">
            <div className="relative">
              <Search className="absolute left-4 top-1/2 transform -translate-y-1/2 h-5 w-5 text-gray-400" />
              <input
                type="text"
                placeholder="Search courses, universities, topics..."
                value={searchQuery}
                onChange={(e) => setSearchQuery(e.target.value)}
                className="w-full pl-12 pr-4 py-3 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-transparent"
              />
              <button
                type="submit"
                className="absolute right-2 top-1/2 transform -translate-y-1/2 bg-blue-600 text-white px-6 py-2 rounded-lg font-medium hover:bg-blue-700 transition-colors"
              >
                Search
              </button>
            </div>
          </form>
        </div>
      </div>

      {/* Content */}
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        <div className="lg:grid lg:grid-cols-4 lg:gap-8">
          {/* Filters Sidebar */}
          <div className="lg:col-span-1 mb-8 lg:mb-0">
            <div className="sticky top-24">
              <SearchFilters
                filters={filters}
                onFiltersChange={setFilters}
                universities={universities}
                isOpen={isFiltersOpen}
                onToggle={() => setIsFiltersOpen(!isFiltersOpen)}
              />
            </div>
          </div>

          {/* Courses Grid */}
          <div className="lg:col-span-3">
            {loading && courses.length === 0 ? (
              <div className="flex items-center justify-center py-12">
                <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-blue-600"></div>
              </div>
            ) : (
              <>
                <div className="flex items-center justify-between mb-6">
                  <p className="text-gray-600">
                    {courses.length} course{courses.length !== 1 ? 's' : ''} found
                  </p>
                  <div className="lg:hidden">
                    <SearchFilters
                      filters={filters}
                      onFiltersChange={setFilters}
                      universities={universities}
                      isOpen={isFiltersOpen}
                      onToggle={() => setIsFiltersOpen(!isFiltersOpen)}
                    />
                  </div>
                </div>

                <div className="grid grid-cols-1 md:grid-cols-2 xl:grid-cols-3 gap-6">
                  {courses.map((course) => (
                    <CourseCard key={course.id} course={course} />
                  ))}
                </div>

                {courses.length === 0 && !loading && (
                  <div className="text-center py-12">
                    <div className="text-gray-500 mb-4">
                      <Search className="h-16 w-16 mx-auto mb-4 opacity-50" />
                      <p className="text-xl">No courses found</p>
                      <p className="text-sm">Try adjusting your search or filters</p>
                    </div>
                  </div>
                )}

                {hasNextPage && (
                  <div className="text-center mt-12">
                    <button
                      onClick={loadMore}
                      disabled={loading}
                      className="bg-blue-600 text-white px-8 py-3 rounded-lg font-semibold hover:bg-blue-700 transition-colors disabled:opacity-50"
                    >
                      {loading ? 'Loading...' : 'Load More Courses'}
                    </button>
                  </div>
                )}
              </>
            )}
          </div>
        </div>
      </div>
    </div>
  );
};

export default CoursesPage;