from django.db import transaction
from django.utils import timezone

from . import models
from .models import Course, Enrollment


@transaction.atomic
def enroll_user_in_course(user, course: Course) -> Enrollment:
    """
    Business logic for enrolling a user:
    - Prevent duplicate enrollments
    - Initialize progress
    - Potentially trigger side effects (signals, notifications)
    """
    enrollment, created = Enrollment.objects.get_or_create(
        user=user,
        course=course,
        defaults={
            'progress': 0.0,
            'created_at': timezone.now(),
        },
    )
    return enrollment


def get_top_courses(limit=10):
    """
    Example 'query' function: return top courses by number of enrollments.
    This is pure business logic (no direct API stuff).
    """
    return (
        Course.objects
        .filter(published=True)
        .annotate(num_enrollments=models.Count('enrollments'))
        .order_by('-num_enrollments')[:limit]
    )
