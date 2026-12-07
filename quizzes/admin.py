from django.contrib import admin
from .models import Quiz, Question, QuizQuestion, Answer, Attempt

class AnswerInline(admin.TabularInline):
    model = Answer
    extra = 1
    fields = ("text", "is_correct")


class QuizQuestionInline(admin.TabularInline):
    model = QuizQuestion
    extra = 1
    fields = ("question", "order", "points")
    ordering = ("order",)
    autocomplete_fields = ("question",)


@admin.register(Question)
class QuestionAdmin(admin.ModelAdmin):
    list_display = ("id", "__str__")
    search_fields = ("text",)
    inlines = [AnswerInline]


@admin.register(Quiz)
class QuizAdmin(admin.ModelAdmin):
    list_display = ("id", "title", "author", "is_published", "created_at")
    list_filter = ("published_at",)
    search_fields = ("title", "description")
    inlines = [QuizQuestionInline]


@admin.register(Attempt)
class AttemptAdmin(admin.ModelAdmin):
    list_display = ("id", "quiz", "user", "score", "started_at", "finished_at")
    list_filter = ("quiz",)
    search_fields = ("quiz__title", "user__username")