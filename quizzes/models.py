from django.conf import settings
from django.db import models
from django.utils import timezone

class Quiz(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    author = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    max_score = models.PositiveIntegerField(default=0)
    is_published = models.BooleanField(default=False)
    time_limit = models.DurationField(null=True, blank=True)
    created_at = models.DateTimeField(default=timezone.now)
    published_date = models.DateTimeField(blank=True, null=True)

    def publish(self):
        self.published_date = timezone.now()
        self.is_published = True
        self.save()

    def unpublish(self):
        self.is_published = False
        self.save()

    def __str__(self):
        return self.title