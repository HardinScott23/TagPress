from django.core.management.base import BaseCommand
from articles.models import Article, Tag


class Command(BaseCommand):
    help = "Создает демонстрационные статьи и теги"

    def handle(self, *args, **options):
        demo_data = [
            {
                "title": "Как начать изучать Django",
                "summary": "Короткий план для первого учебного проекта на Django.",
                "content": "Django помогает быстро создать backend: модели описывают таблицы, views отвечают на запросы, а serializers превращают данные в JSON.",
                "author_name": "Иван Петров",
                "tags": ["Django", "Python", "Backend"],
            },
            {
                "title": "Зачем нужны теги на сайте статей",
                "summary": "Теги помогают группировать материалы и быстро находить нужные публикации.",
                "content": "Если статья относится к Python и базам данных, пользователь может открыть соответствующий тег и увидеть все похожие материалы.",
                "author_name": "Мария Смирнова",
                "tags": ["Теги", "Поиск", "UX"],
            },
            {
                "title": "REST API простыми словами",
                "summary": "Что происходит, когда frontend обращается к backend через HTTP-запрос.",
                "content": "Frontend отправляет GET, POST, PUT или DELETE запрос. Backend получает запрос, работает с базой данных и возвращает ответ в формате JSON.",
                "author_name": "Алексей Иванов",
                "tags": ["REST", "API", "Frontend"],
            },
        ]

        for item in demo_data:
            tag_names = item.pop("tags")
            article, _created = Article.objects.get_or_create(title=item["title"], defaults=item)
            tags = [Tag.objects.get_or_create(name=name)[0] for name in tag_names]
            article.tags.set(tags)

        self.stdout.write(self.style.SUCCESS("Демо-данные успешно созданы."))
