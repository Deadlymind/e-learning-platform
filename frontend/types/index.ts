export type UserRole = 'STUDENT' | 'INSTRUCTOR' | 'ADMIN';

export type CourseLevel = 'BEGINNER' | 'INTERMEDIATE' | 'ADVANCED';

export type QuestionType = 'SINGLE_CHOICE' | 'MULTIPLE_CHOICE';

export interface User {
  id: number;
  email: string;
  username: string;
  first_name: string;
  last_name: string;
  role: UserRole;
  bio?: string;
  avatar?: string;
  title?: string;
  date_joined: string;
}

export interface Category {
  id: number;
  name: string;
  slug: string;
  description: string;
  created_at: string;
}

export interface Instructor {
  id: number;
  first_name: string;
  last_name: string;
  email: string;
  bio?: string;
  avatar?: string;
  title?: string;
}

export interface Lesson {
  id: number;
  module?: number;
  title: string;
  content: string;
  video_url?: string;
  resources?: string;
  order: number;
  is_preview: boolean;
  duration_minutes: number;
  created_at: string;
  updated_at: string;
}

export interface Module {
  id: number;
  course?: number;
  title: string;
  description: string;
  order: number;
  lessons?: Lesson[];
  lesson_count?: number;
  created_at: string;
  updated_at: string;
}

export interface Course {
  id: number;
  title: string;
  slug: string;
  short_description: string;
  long_description?: string;
  thumbnail?: string;
  category?: Category;
  category_id?: number;
  category_name?: string;
  level: CourseLevel;
  language: string;
  estimated_duration_minutes: number;
  is_published?: boolean;
  instructor?: Instructor;
  instructor_name?: string;
  modules?: Module[];
  total_lessons?: number;
  total_enrollments?: number;
  created_at: string;
  updated_at?: string;
}

export interface Enrollment {
  id: number;
  user: number;
  course: Course;
  course_id?: number;
  created_at: string;
  is_active: boolean;
}

export interface LessonProgress {
  id: number;
  user: number;
  lesson: number;
  lesson_title?: string;
  is_completed: boolean;
  completed_at?: string;
  created_at: string;
  updated_at: string;
}

export interface CourseProgress {
  id: number;
  user: number;
  course: Course;
  progress_percent: number;
  last_accessed_lesson?: number;
  last_accessed_lesson_title?: string;
  created_at: string;
  updated_at: string;
}

export interface Option {
  id: number;
  text: string;
  is_correct?: boolean;
  order: number;
}

export interface Question {
  id: number;
  quiz?: number;
  text: string;
  question_type: QuestionType;
  order: number;
  options: Option[];
}

export interface Quiz {
  id: number;
  course?: number;
  course_title?: string;
  title: string;
  description: string;
  is_published?: boolean;
  passing_score: number;
  total_questions?: number;
  questions?: Question[];
  created_at: string;
  updated_at?: string;
}

export interface QuizAnswer {
  id: number;
  question: Question;
  selected_options: Option[];
  correct_options?: Option[];
  is_correct: boolean;
  created_at: string;
}

export interface QuizAttempt {
  id: number;
  quiz: Quiz;
  quiz_title?: string;
  user: number;
  score: number;
  total_questions: number;
  correct_answers: number;
  is_passed?: boolean;
  answers?: QuizAnswer[];
  started_at: string;
  completed_at?: string;
}

export interface AuthTokens {
  access: string;
  refresh: string;
}

export interface LoginCredentials {
  email: string;
  password: string;
}

export interface RegisterData {
  email: string;
  username: string;
  password: string;
  password2: string;
  first_name: string;
  last_name: string;
  role?: UserRole;
}

export interface AdminDashboardStats {
  users: {
    total: number;
    students: number;
    instructors: number;
    admins: number;
  };
  courses: {
    total: number;
    published: number;
    unpublished: number;
  };
  enrollments: {
    total: number;
    active: number;
  };
  quiz_attempts: number;
}

export interface QuizSubmission {
  quiz_id: number;
  answers: {
    question_id: number;
    selected_option_ids: number[];
  }[];
}

export interface ApiError {
  message: string;
  errors?: Record<string, string[]>;
}
