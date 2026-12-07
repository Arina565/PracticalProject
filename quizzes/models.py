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

class Question(models.Model):
    text = models.TextField("Текст вопроса")

    class Meta:
        verbose_name = "Вопрос"
        verbose_name_plural = "Вопросы"

    def __str__(self):
        return self.text

class QuizQuestion(models.Model):
    quiz = models.ForeignKey(Quiz,related_name="quiz_questions", on_delete=models.CASCADE, verbose_name="Тест")
    question = models.ForeignKey(Question, related_name="quiz_questions", on_delete=models.CASCADE, verbose_name="Вопрос")
    order = models.PositiveIntegerField("Порядок")
    points = models.PositiveIntegerField("Кол-во баллов", default=1)

    class Meta:
        verbose_name = "Вопрос в тесте"
        verbose_name_plural = "Вопросы в тесте"
        unique_together = [('quiz', 'question'), ('quiz', 'order')]
        ordering = ['order']


class Answer(models.Model):
    question = models.ForeignKey(Question, related_name = "answers", on_delete=models.CASCADE)
    text = models.TextField("Ответ")
    is_correct = models.BooleanField(default=False)

    class Meta:
        verbose_name = "Ответ"
        verbose_name_plural = "Ответы"

    def __str__(self):
        return self.text

class Attempt(models.Model):
    quiz = models.ForeignKey(Quiz, on_delete=models.CASCADE, verbose_name="Тест", related_name="attempts")
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL,null=True, blank=True, related_name="attempts")
    score = models.PositiveIntegerField("Баллы", null=True, blank=True)
    started_at = models.DateTimeField("Начало", auto_now_add=True)
    finished_at = models.DateTimeField("Окончание", null=True, blank=True)

    class Meta:
        verbose_name = "Попытка"
        verbose_name_plural = "Попытки"