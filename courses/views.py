from rest_framework import generics, permissions
from django_filters.rest_framework import DjangoFilterBackend

from .models import Course, Category, Enrollment
from .serializers import (
    CourseListSerializer,
    CourseDetailSerializer,
    CategorySerializer,
    EnrollmentSerializer,
    CourseCreateUpdateSerializer,
)


class CourseListAPIView(generics.ListCreateAPIView):
    permission_classes = [permissions.AllowAny]
    serializer_class = CourseListSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['category', 'published', 'tags']

    def get_queryset(self):
        # Efficient: join category + prefetch tags (many-to-many)
        qs = Course.objects.select_related('category').prefetch_related('tags')
        published_only = self.request.query_params.get('published_only')
        if published_only == '1':
            qs = qs.filter(published=True)
        return qs
    def get_serializer_class(self):
        if self.request.method == 'GET':
            return CourseListSerializer
        # POST
        return CourseCreateUpdateSerializer

class CourseDetailAPIView(generics.RetrieveUpdateDestroyAPIView):
    permission_classes = [permissions.AllowAny]

    def get_queryset(self):
        # For details, also prefetch lessons and tags
        return (
            Course.objects
            .select_related('category')
            .prefetch_related('tags', 'lessons')
        )

    def get_serializer_class(self):
        if self.request.method == 'GET':
            return CourseDetailSerializer
        return CourseListSerializer


class CategoryListAPIView(generics.ListCreateAPIView):
    queryset = Category.objects.all().order_by('name')
    serializer_class = CategorySerializer
    permission_classes = [permissions.AllowAny]


class EnrollmentListCreateAPIView(generics.ListCreateAPIView):
    serializer_class = EnrollmentSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        # filter enrollments of the current user
        return (
            Enrollment.objects
            .select_related('course', 'user', 'course__category')
            .filter(user=self.request.user)
        )

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)
