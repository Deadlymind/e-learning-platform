import type {
  User,
  Course,
  Category,
  Enrollment,
  Quiz,
  QuizAttempt,
  CourseProgress,
  AuthTokens,
  LoginCredentials,
  RegisterData,
  Module,
  Lesson,
  QuizSubmission,
  AdminDashboardStats,
  ApiError
} from '@/types';

const API_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000/api';

class ApiClient {
  private baseURL: string;

  constructor(baseURL: string) {
    this.baseURL = baseURL;
  }

  private getAuthHeaders(): HeadersInit {
    const token = this.getAccessToken();
    if (token) {
      return {
        'Authorization': `Bearer ${token}`,
        'Content-Type': 'application/json',
      };
    }
    return {
      'Content-Type': 'application/json',
    };
  }

  private getAccessToken(): string | null {
    if (typeof window === 'undefined') return null;
    return localStorage.getItem('access_token');
  }

  private getRefreshToken(): string | null {
    if (typeof window === 'undefined') return null;
    return localStorage.getItem('refresh_token');
  }

  private setTokens(access: string, refresh: string) {
    if (typeof window === 'undefined') return;
    localStorage.setItem('access_token', access);
    localStorage.setItem('refresh_token', refresh);
  }

  private clearTokens() {
    if (typeof window === 'undefined') return;
    localStorage.removeItem('access_token');
    localStorage.removeItem('refresh_token');
  }

  private async refreshAccessToken(): Promise<boolean> {
    const refreshToken = this.getRefreshToken();
    if (!refreshToken) return false;

    try {
      const response = await fetch(`${this.baseURL}/auth/refresh/`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ refresh: refreshToken }),
      });

      if (response.ok) {
        const data = await response.json();
        localStorage.setItem('access_token', data.access);
        return true;
      }

      this.clearTokens();
      return false;
    } catch (error) {
      this.clearTokens();
      return false;
    }
  }

  private async request<T>(
    endpoint: string,
    options: RequestInit = {}
  ): Promise<T> {
    const url = `${this.baseURL}${endpoint}`;
    const headers = this.getAuthHeaders();

    try {
      let response = await fetch(url, {
        ...options,
        headers: {
          ...headers,
          ...options.headers,
        },
      });

      // If unauthorized, try to refresh token
      if (response.status === 401 && this.getRefreshToken()) {
        const refreshed = await this.refreshAccessToken();
        if (refreshed) {
          // Retry the request with new token
          const newHeaders = this.getAuthHeaders();
          response = await fetch(url, {
            ...options,
            headers: {
              ...newHeaders,
              ...options.headers,
            },
          });
        }
      }

      if (!response.ok) {
        const error: ApiError = await response.json().catch(() => ({
          message: response.statusText,
        }));
        throw error;
      }

      // Handle 204 No Content
      if (response.status === 204) {
        return {} as T;
      }

      return await response.json();
    } catch (error) {
      throw error;
    }
  }

  // Authentication
  async login(credentials: LoginCredentials): Promise<AuthTokens> {
    const tokens = await this.request<AuthTokens>('/auth/login/', {
      method: 'POST',
      body: JSON.stringify(credentials),
    });
    this.setTokens(tokens.access, tokens.refresh);
    return tokens;
  }

  async register(data: RegisterData): Promise<{ user: User; message: string }> {
    return this.request('/auth/register/', {
      method: 'POST',
      body: JSON.stringify(data),
    });
  }

  async getCurrentUser(): Promise<User> {
    return this.request<User>('/auth/me/');
  }

  async updateProfile(data: Partial<User>): Promise<User> {
    return this.request<User>('/auth/me/', {
      method: 'PATCH',
      body: JSON.stringify(data),
    });
  }

  logout() {
    this.clearTokens();
  }

  isAuthenticated(): boolean {
    return !!this.getAccessToken();
  }

  // Categories
  async getCategories(): Promise<Category[]> {
    return this.request<Category[]>('/categories/');
  }

  // Courses
  async getCourses(params?: {
    category?: number;
    level?: string;
    search?: string;
  }): Promise<{ results: Course[]; count: number }> {
    const queryParams = new URLSearchParams();
    if (params?.category) queryParams.append('category', params.category.toString());
    if (params?.level) queryParams.append('level', params.level);
    if (params?.search) queryParams.append('search', params.search);

    const query = queryParams.toString();
    return this.request<{ results: Course[]; count: number }>(
      `/courses/${query ? `?${query}` : ''}`
    );
  }

  async getCourse(slug: string): Promise<Course> {
    return this.request<Course>(`/courses/${slug}/`);
  }

  async getCourseModules(slug: string): Promise<Module[]> {
    return this.request<Module[]>(`/courses/${slug}/modules/`);
  }

  async getLesson(id: number): Promise<Lesson> {
    return this.request<Lesson>(`/lessons/${id}/`);
  }

  // Enrollments
  async getEnrollments(): Promise<Enrollment[]> {
    return this.request<Enrollment[]>('/enrollments/');
  }

  async enrollInCourse(courseId: number): Promise<Enrollment> {
    return this.request<Enrollment>('/enrollments/', {
      method: 'POST',
      body: JSON.stringify({ course_id: courseId }),
    });
  }

  // Progress
  async getCourseProgress(courseId: number): Promise<{
    course_progress: CourseProgress;
    lesson_progress: any[];
  }> {
    return this.request(`/progress/course/${courseId}/`);
  }

  async completeLesson(lessonId: number, isCompleted: boolean = true): Promise<any> {
    return this.request('/progress/lesson/complete/', {
      method: 'POST',
      body: JSON.stringify({ lesson_id: lessonId, is_completed: isCompleted }),
    });
  }

  // Quizzes
  async getQuizzes(courseId?: number): Promise<Quiz[]> {
    const query = courseId ? `?course_id=${courseId}` : '';
    return this.request<Quiz[]>(`/quizzes/${query}`);
  }

  async getQuiz(id: number): Promise<Quiz> {
    return this.request<Quiz>(`/quizzes/${id}/`);
  }

  async submitQuiz(submission: QuizSubmission): Promise<QuizAttempt> {
    return this.request<QuizAttempt>('/quizzes/submit/', {
      method: 'POST',
      body: JSON.stringify(submission),
    });
  }

  async getQuizAttempts(quizId?: number): Promise<QuizAttempt[]> {
    const query = quizId ? `?quiz_id=${quizId}` : '';
    return this.request<QuizAttempt[]>(`/quiz-attempts/${query}`);
  }

  async getQuizAttempt(id: number): Promise<QuizAttempt> {
    return this.request<QuizAttempt>(`/quiz-attempts/${id}/`);
  }

  // Instructor
  async getInstructorCourses(): Promise<Course[]> {
    return this.request<Course[]>('/instructor/courses/');
  }

  async createCourse(data: Partial<Course>): Promise<Course> {
    return this.request<Course>('/instructor/courses/', {
      method: 'POST',
      body: JSON.stringify(data),
    });
  }

  async updateCourse(id: number, data: Partial<Course>): Promise<Course> {
    return this.request<Course>(`/instructor/courses/${id}/`, {
      method: 'PATCH',
      body: JSON.stringify(data),
    });
  }

  async deleteCourse(id: number): Promise<void> {
    return this.request(`/instructor/courses/${id}/`, {
      method: 'DELETE',
    });
  }

  async getInstructorModules(courseId: number): Promise<Module[]> {
    return this.request<Module[]>(`/instructor/courses/${courseId}/modules/`);
  }

  async createModule(courseId: number, data: Partial<Module>): Promise<Module> {
    return this.request<Module>(`/instructor/courses/${courseId}/modules/`, {
      method: 'POST',
      body: JSON.stringify(data),
    });
  }

  async updateModule(courseId: number, moduleId: number, data: Partial<Module>): Promise<Module> {
    return this.request<Module>(`/instructor/courses/${courseId}/modules/${moduleId}/`, {
      method: 'PATCH',
      body: JSON.stringify(data),
    });
  }

  async deleteModule(courseId: number, moduleId: number): Promise<void> {
    return this.request(`/instructor/courses/${courseId}/modules/${moduleId}/`, {
      method: 'DELETE',
    });
  }

  async getInstructorLessons(courseId: number, moduleId?: number): Promise<Lesson[]> {
    const query = moduleId ? `?module_id=${moduleId}` : '';
    return this.request<Lesson[]>(`/instructor/courses/${courseId}/lessons/${query}`);
  }

  async createLesson(courseId: number, data: Partial<Lesson>): Promise<Lesson> {
    return this.request<Lesson>(`/instructor/courses/${courseId}/lessons/`, {
      method: 'POST',
      body: JSON.stringify(data),
    });
  }

  async updateLesson(courseId: number, lessonId: number, data: Partial<Lesson>): Promise<Lesson> {
    return this.request<Lesson>(`/instructor/courses/${courseId}/lessons/${lessonId}/`, {
      method: 'PATCH',
      body: JSON.stringify(data),
    });
  }

  async deleteLesson(courseId: number, lessonId: number): Promise<void> {
    return this.request(`/instructor/courses/${courseId}/lessons/${lessonId}/`, {
      method: 'DELETE',
    });
  }

  // Admin
  async getAdminDashboardStats(): Promise<AdminDashboardStats> {
    return this.request<AdminDashboardStats>('/admin/dashboard/summary/');
  }

  async getUsers(): Promise<User[]> {
    return this.request<User[]>('/admin/users/');
  }

  async toggleUserActive(userId: number): Promise<any> {
    return this.request(`/admin/users/${userId}/toggle_active/`, {
      method: 'PATCH',
    });
  }

  async getAdminCourses(): Promise<Course[]> {
    return this.request<Course[]>('/admin/courses/');
  }

  async toggleCoursePublished(courseId: number): Promise<any> {
    return this.request(`/admin/courses/${courseId}/toggle_published/`, {
      method: 'PATCH',
    });
  }
}

export const api = new ApiClient(API_URL);
