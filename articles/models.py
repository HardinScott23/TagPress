from django.db import models
from django.utils.text import slugify


def make_unique_slug(model_class, value: str, instance_pk: int | None = None) -> str:
    base_slug = slugify(value, allow_unicode=True) or "item"
    slug = base_slug
    number = 2
    queryset = model_class.objects.all()
    if instance_pk:
        queryset = queryset.exclude(pk=instance_pk)

    while queryset.filter(slug=slug).exists():
        slug = f"{base_slug}-{number}"
        number += 1
    return slug


class Tag(models.Model):
    name = models.CharField("Название", max_length=50, unique=True)
    slug = models.SlugField("URL-имя", max_length=60, unique=True, blank=True, allow_unicode=True)
    description = models.CharField("Описание", max_length=200, blank=True)

    class Meta:
        ordering = ["name"]
        verbose_name = "Тег"
        verbose_name_plural = "Теги"

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = make_unique_slug(Tag, self.name, self.pk)
        super().save(*args, **kwargs)

    def __str__(self) -> str:
        return self.name


class Article(models.Model):
    class Status(models.TextChoices):
        DRAFT = "draft", "Черновик"
        PUBLISHED = "published", "Опубликована"

    title = models.CharField("Заголовок", max_length=150)
    slug = models.SlugField("URL-имя", max_length=170, unique=True, blank=True, allow_unicode=True)
    summary = models.CharField("Краткое описание", max_length=300, blank=True)
    content = models.TextField("Текст статьи")
    author_name = models.CharField("Автор", max_length=80, default="Студент")
    status = models.CharField("Статус", max_length=20, choices=Status.choices, default=Status.PUBLISHED)
    tags = models.ManyToManyField(Tag, related_name="articles", blank=True, verbose_name="Теги")
    created_at = models.DateTimeField("Создана", auto_now_add=True)
    updated_at = models.DateTimeField("Обновлена", auto_now=True)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "Статья"
        verbose_name_plural = "Статьи"

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = make_unique_slug(Article, self.title, self.pk)
        super().save(*args, **kwargs)

    def __str__(self) -> str:
        return self.title
