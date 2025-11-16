from django.contrib import admin
from django.urls import path
from courses import views as course_views

urlpatterns = [
    path('admin/', admin.site.urls),

    path('api/categories/', course_views.CategoryListAPIView.as_view(), name='category-list'),
    path('api/courses/', course_views.CourseListAPIView.as_view(), name='course-list'),
    path('api/courses/<int:pk>/', course_views.CourseDetailAPIView.as_view(), name='course-detail'),
    path('api/enrollments/', course_views.EnrollmentListCreateAPIView.as_view(), name='enrollment-list-create'),
]
