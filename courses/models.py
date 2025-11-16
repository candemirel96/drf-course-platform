from django.conf import settings
from django.db import models


class Category(models.Model):
    name = models.CharField(max_length=100, unique=True, db_index=True)
    slug = models.SlugField(max_length=120, unique=True)

    class Meta:
        indexes = [
            models.Index(fields=['name']),
        ]

    def __str__(self):
        return self.name


class Tag(models.Model):
    name = models.CharField(max_length=50, unique=True, db_index=True)

    def __str__(self):
        return self.name


class Course(models.Model):
    category = models.ForeignKey(
        Category,
        on_delete=models.PROTECT,
        related_name='courses',
        db_index=True,  # index on foreign key
    )
    title = models.CharField(max_length=200, db_index=True)
    slug = models.SlugField(max_length=220, unique=True)
    description = models.TextField(blank=True)
    tags = models.ManyToManyField(Tag, related_name='courses', blank=True)
    published = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True, db_index=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        indexes = [
            models.Index(fields=['published', 'created_at']),
        ]

    def __str__(self):
        return self.title

    # Example business logic on the model itself
    def publish(self):
        self.published = True
        self.save(update_fields=['published'])


class Lesson(models.Model):
    course = models.ForeignKey(
        Course,
        on_delete=models.CASCADE,
        related_name='lessons',
        db_index=True,
    )
    title = models.CharField(max_length=200)
    order = models.PositiveIntegerField(default=1, db_index=True)
    content = models.TextField(blank=True)

    class Meta:
        ordering = ['order']
        unique_together = ('course', 'order')

    def __str__(self):
        return f'{self.course.title} – {self.title}'


class Enrollment(models.Model):
    # Many-to-one to User
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='enrollments',
        db_index=True,
    )
    # Many-to-one to Course
    course = models.ForeignKey(
        Course,
        on_delete=models.CASCADE,
        related_name='enrollments',
        db_index=True,
    )
    created_at = models.DateTimeField(auto_now_add=True, db_index=True)
    progress = models.DecimalField(max_digits=5, decimal_places=2, default=0.0)

    class Meta:
        unique_together = ('user', 'course')  # user can enroll only once
        indexes = [
            models.Index(fields=['user', 'course']),
            models.Index(fields=['created_at']),
        ]

    def __str__(self):
        return f'{self.user} – {self.course}'
