
from django.db import migrations, models


class Migration(migrations.Migration):
    initial = True

    dependencies = []

    operations = [
        migrations.CreateModel(
            name="Tag",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("name", models.CharField(max_length=50, unique=True, verbose_name="Название")),
                ("slug", models.SlugField(allow_unicode=True, blank=True, max_length=60, unique=True, verbose_name="URL-имя")),
                ("description", models.CharField(blank=True, max_length=200, verbose_name="Описание")),
            ],
            options={
                "verbose_name": "Тег",
                "verbose_name_plural": "Теги",
                "ordering": ["name"],
            },
        ),
        migrations.CreateModel(
            name="Article",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("title", models.CharField(max_length=150, verbose_name="Заголовок")),
                ("slug", models.SlugField(allow_unicode=True, blank=True, max_length=170, unique=True, verbose_name="URL-имя")),
                ("summary", models.CharField(blank=True, max_length=300, verbose_name="Краткое описание")),
                ("content", models.TextField(verbose_name="Текст статьи")),
                ("author_name", models.CharField(default="Студент", max_length=80, verbose_name="Автор")),
                ("status", models.CharField(choices=[("draft", "Черновик"), ("published", "Опубликована")], default="published", max_length=20, verbose_name="Статус")),
                ("created_at", models.DateTimeField(auto_now_add=True, verbose_name="Создана")),
                ("updated_at", models.DateTimeField(auto_now=True, verbose_name="Обновлена")),
                ("tags", models.ManyToManyField(blank=True, related_name="articles", to="articles.tag", verbose_name="Теги")),
            ],
            options={
                "verbose_name": "Статья",
                "verbose_name_plural": "Статьи",
                "ordering": ["-created_at"],
            },
        ),
    ]
