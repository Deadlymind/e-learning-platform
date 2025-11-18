'use client';

import { useEffect, useState } from 'react';
import { useParams, useRouter } from 'next/navigation';
import { api } from '@/lib/api';
import { useAuth } from '@/contexts/AuthContext';
import { Button } from '@/components/ui/button';
import { Card, CardContent } from '@/components/ui/card';
import { Badge } from '@/components/ui/badge';
import type { Course, Module } from '@/types';
import { Clock, BookOpen, BarChart, ChevronDown, ChevronUp } from 'lucide-react';

export default function CourseDetailPage() {
  const params = useParams();
  const router = useRouter();
  const { isAuthenticated } = useAuth();
  const [course, setCourse] = useState<Course | null>(null);
  const [modules, setModules] = useState<Module[]>([]);
  const [loading, setLoading] = useState(true);
  const [enrolling, setEnrolling] = useState(false);
  const [isEnrolled, setIsEnrolled] = useState(false);
  const [expandedModules, setExpandedModules] = useState<number[]>([]);

  useEffect(() => {
    if (params.slug) {
      loadCourse();
      loadModules();
      checkEnrollment();
    }
  }, [params.slug]);

  const loadCourse = async () => {
    try {
      const data = await api.getCourse(params.slug as string);
      setCourse(data);
    } catch (error) {
      console.error('Failed to load course:', error);
    } finally {
      setLoading(false);
    }
  };

  const loadModules = async () => {
    try {
      const data = await api.getCourseModules(params.slug as string);
      setModules(data);
    } catch (error) {
      console.error('Failed to load modules:', error);
    }
  };

  const checkEnrollment = async () => {
    if (!isAuthenticated) return;

    try {
      const enrollments = await api.getEnrollments();
      const enrolled = enrollments.some(
        (e) => e.course.slug === params.slug && e.is_active
      );
      setIsEnrolled(enrolled);
    } catch (error) {
      console.error('Failed to check enrollment:', error);
    }
  };

  const handleEnroll = async () => {
    if (!isAuthenticated) {
      router.push('/auth/login');
      return;
    }

    setEnrolling(true);
    try {
      await api.enrollInCourse(course!.id);
      setIsEnrolled(true);
      router.push('/dashboard');
    } catch (error: any) {
      alert(error.message || 'Failed to enroll in course');
    } finally {
      setEnrolling(false);
    }
  };

  const toggleModule = (moduleId: number) => {
    setExpandedModules((prev) =>
      prev.includes(moduleId)
        ? prev.filter((id) => id !== moduleId)
        : [...prev, moduleId]
    );
  };

  if (loading) {
    return (
      <div className="container mx-auto px-4 py-16 text-center">
        <p className="text-gray-500">Loading course...</p>
      </div>
    );
  }

  if (!course) {
    return (
      <div className="container mx-auto px-4 py-16 text-center">
        <p className="text-gray-500">Course not found</p>
      </div>
    );
  }

  const getLevelColor = (level: string) => {
    switch (level) {
      case 'BEGINNER':
        return 'bg-green-100 text-green-800';
      case 'INTERMEDIATE':
        return 'bg-yellow-100 text-yellow-800';
      case 'ADVANCED':
        return 'bg-red-100 text-red-800';
      default:
        return 'bg-gray-100 text-gray-800';
    }
  };

  return (
    <div>
      {/* Hero Section */}
      <div className="bg-gradient-to-r from-blue-600 to-purple-600 text-white py-16">
        <div className="container mx-auto px-4">
          <div className="max-w-3xl">
            <h1 className="text-4xl font-bold mb-4">{course.title}</h1>
            <p className="text-xl mb-6 opacity-90">{course.short_description}</p>

            <div className="flex flex-wrap items-center gap-4 mb-6">
              <Badge className={getLevelColor(course.level)} variant="outline">
                {course.level}
              </Badge>
              {course.category?.name && (
                <Badge variant="secondary">{course.category.name}</Badge>
              )}
              {course.language && (
                <span className="text-sm opacity-90">{course.language}</span>
              )}
            </div>

            <div className="flex flex-wrap gap-6 text-sm">
              {course.estimated_duration_minutes > 0 && (
                <div className="flex items-center gap-2">
                  <Clock className="h-4 w-4" />
                  <span>{Math.floor(course.estimated_duration_minutes / 60)} hours</span>
                </div>
              )}
              {course.total_lessons && (
                <div className="flex items-center gap-2">
                  <BookOpen className="h-4 w-4" />
                  <span>{course.total_lessons} lessons</span>
                </div>
              )}
              <div className="flex items-center gap-2">
                <BarChart className="h-4 w-4" />
                <span>{course.total_enrollments || 0} students</span>
              </div>
            </div>
          </div>
        </div>
      </div>

      <div className="container mx-auto px-4 py-12">
        <div className="grid lg:grid-cols-3 gap-8">
          <div className="lg:col-span-2">
            <div className="mb-8">
              <h2 className="text-2xl font-bold mb-4">About this course</h2>
              <div className="prose max-w-none">
                <p>{course.long_description}</p>
              </div>
            </div>

            {course.instructor && (
              <div className="mb-8">
                <h2 className="text-2xl font-bold mb-4">Instructor</h2>
                <Card>
                  <CardContent className="flex items-start gap-4 pt-6">
                    <div>
                      <h3 className="font-semibold text-lg">
                        {course.instructor.first_name} {course.instructor.last_name}
                      </h3>
                      {course.instructor.title && (
                        <p className="text-sm text-gray-600">{course.instructor.title}</p>
                      )}
                      {course.instructor.bio && (
                        <p className="mt-2 text-sm text-gray-700">{course.instructor.bio}</p>
                      )}
                    </div>
                  </CardContent>
                </Card>
              </div>
            )}

            {modules.length > 0 && (
              <div>
                <h2 className="text-2xl font-bold mb-4">Course Content</h2>
                <div className="space-y-2">
                  {modules.map((module) => (
                    <Card key={module.id}>
                      <CardContent className="p-4">
                        <button
                          onClick={() => toggleModule(module.id)}
                          className="w-full flex items-center justify-between text-left"
                        >
                          <div>
                            <h3 className="font-semibold">{module.title}</h3>
                            {module.description && (
                              <p className="text-sm text-gray-600 mt-1">
                                {module.description}
                              </p>
                            )}
                          </div>
                          {expandedModules.includes(module.id) ? (
                            <ChevronUp className="h-5 w-5" />
                          ) : (
                            <ChevronDown className="h-5 w-5" />
                          )}
                        </button>

                        {expandedModules.includes(module.id) && module.lessons && (
                          <div className="mt-4 pl-4 space-y-2">
                            {module.lessons.map((lesson) => (
                              <div
                                key={lesson.id}
                                className="flex items-center justify-between py-2 border-t"
                              >
                                <span className="text-sm">{lesson.title}</span>
                                {lesson.duration_minutes > 0 && (
                                  <span className="text-xs text-gray-500">
                                    {lesson.duration_minutes} min
                                  </span>
                                )}
                              </div>
                            ))}
                          </div>
                        )}
                      </CardContent>
                    </Card>
                  ))}
                </div>
              </div>
            )}
          </div>

          <div>
            <Card className="sticky top-20">
              <CardContent className="pt-6">
                {isEnrolled ? (
                  <>
                    <div className="mb-4 p-3 bg-green-50 text-green-700 rounded-md text-sm text-center">
                      You are enrolled in this course
                    </div>
                    <Button
                      className="w-full"
                      onClick={() => router.push('/dashboard')}
                    >
                      Go to Dashboard
                    </Button>
                  </>
                ) : (
                  <>
                    <div className="mb-6">
                      <div className="text-3xl font-bold mb-2">Free</div>
                      <p className="text-sm text-gray-600">
                        Enroll now and start learning
                      </p>
                    </div>
                    <Button
                      className="w-full"
                      size="lg"
                      onClick={handleEnroll}
                      disabled={enrolling}
                    >
                      {enrolling ? 'Enrolling...' : 'Enroll Now'}
                    </Button>
                  </>
                )}

                <div className="mt-6 pt-6 border-t space-y-3">
                  <h3 className="font-semibold">This course includes:</h3>
                  <ul className="space-y-2 text-sm text-gray-600">
                    {course.total_lessons && (
                      <li className="flex items-start gap-2">
                        <BookOpen className="h-4 w-4 mt-0.5" />
                        <span>{course.total_lessons} lessons</span>
                      </li>
                    )}
                    {course.estimated_duration_minutes > 0 && (
                      <li className="flex items-start gap-2">
                        <Clock className="h-4 w-4 mt-0.5" />
                        <span>
                          {Math.floor(course.estimated_duration_minutes / 60)} hours of content
                        </span>
                      </li>
                    )}
                  </ul>
                </div>
              </CardContent>
            </Card>
          </div>
        </div>
      </div>
    </div>
  );
}
