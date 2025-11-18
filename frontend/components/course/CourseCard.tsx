import Link from 'next/link';
import { Card, CardContent, CardFooter, CardHeader } from '@/components/ui/card';
import { Badge } from '@/components/ui/badge';
import { Clock, BookOpen, Users } from 'lucide-react';
import type { Course } from '@/types';

interface CourseCardProps {
  course: Course;
}

export function CourseCard({ course }: CourseCardProps) {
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

  const formatDuration = (minutes: number) => {
    if (minutes < 60) return `${minutes}m`;
    const hours = Math.floor(minutes / 60);
    const mins = minutes % 60;
    return mins > 0 ? `${hours}h ${mins}m` : `${hours}h`;
  };

  return (
    <Link href={`/courses/${course.slug}`}>
      <Card className="h-full hover:shadow-lg transition-shadow cursor-pointer">
        {course.thumbnail && (
          <div className="aspect-video w-full overflow-hidden rounded-t-lg bg-gray-100">
            <img
              src={course.thumbnail}
              alt={course.title}
              className="w-full h-full object-cover"
            />
          </div>
        )}

        <CardHeader>
          <div className="flex items-start justify-between gap-2 mb-2">
            <h3 className="font-semibold text-lg line-clamp-2">{course.title}</h3>
          </div>

          <div className="flex items-center gap-2 flex-wrap">
            <Badge className={getLevelColor(course.level)} variant="outline">
              {course.level}
            </Badge>
            {course.category_name && (
              <Badge variant="outline">{course.category_name}</Badge>
            )}
          </div>
        </CardHeader>

        <CardContent>
          <p className="text-sm text-gray-600 line-clamp-2">
            {course.short_description}
          </p>
        </CardContent>

        <CardFooter className="flex items-center justify-between text-xs text-gray-500">
          <div className="flex items-center gap-4">
            {course.estimated_duration_minutes > 0 && (
              <div className="flex items-center gap-1">
                <Clock className="h-3 w-3" />
                <span>{formatDuration(course.estimated_duration_minutes)}</span>
              </div>
            )}

            {course.total_lessons && course.total_lessons > 0 && (
              <div className="flex items-center gap-1">
                <BookOpen className="h-3 w-3" />
                <span>{course.total_lessons} lessons</span>
              </div>
            )}

            {course.total_enrollments && course.total_enrollments > 0 && (
              <div className="flex items-center gap-1">
                <Users className="h-3 w-3" />
                <span>{course.total_enrollments}</span>
              </div>
            )}
          </div>
        </CardFooter>

        {course.instructor_name && (
          <CardFooter className="pt-0 text-xs text-gray-500">
            By {course.instructor_name}
          </CardFooter>
        )}
      </Card>
    </Link>
  );
}
