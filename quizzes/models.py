from django.conf import settings
from django.db import models
from django.utils import timezone

class Quiz(models.Model):
    title = models.CharField("Название", max_length=200)
    description = models.TextField("Описание", blank=True)
    author = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT,related_name='quizzes', verbose_name="Автор")
    time_limit = models.PositiveIntegerField("Ограничение по времени", null=True, blank=True)
    created_at = models.DateTimeField("Дата создания",  auto_now_add=True)
    published_at = models.DateTimeField("Дата публикации",null=True, blank=True)

    @property
    def is_published(self):
        return self.published_at is not None

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = "Тест"
        verbose_name_plural = "Тесты"
        ordering = ['-created_at']

    def publish(self) -> None:
        self.published_at = timezone.now()
        self.save(update_fields=['published_at'])

    def unpublish(self) -> None:
        self.published_at = None
        self.save(update_fields=["published_at"])