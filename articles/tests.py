from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase
from .models import Article, Tag


class ArticleApiTests(APITestCase):
    def setUp(self):
        self.python = Tag.objects.create(name="Python")
        self.django = Tag.objects.create(name="Django")
        self.article = Article.objects.create(
            title="Первый материал про Django",
            summary="Краткое описание статьи",
            content="Полный текст статьи про Django и backend-разработку для учебного проекта.",
            author_name="Тестовый автор",
        )
        self.article.tags.set([self.python, self.django])

    def test_articles_list_returns_results(self):
        response = self.client.get("/api/articles/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["count"], 1)
        self.assertEqual(response.data["results"][0]["title"], "Первый материал про Django")

    def test_create_article_with_tags(self):
        payload = {
            "title": "Новая статья про REST API",
            "summary": "Описание новой статьи",
            "content": "Достаточно длинный текст новой статьи, чтобы пройти базовую валидацию поля content.",
            "author_name": "Анна",
            "tag_names": ["REST", "API"],
        }
        response = self.client.post("/api/articles/", payload, format="json")
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Article.objects.count(), 2)
        self.assertTrue(Tag.objects.filter(name="REST").exists())

    def test_filter_articles_by_tag(self):
        response = self.client.get(f"/api/articles/?tag={self.django.slug}")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["count"], 1)

    def test_search_articles(self):
        response = self.client.get("/api/articles/?search=backend")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["count"], 1)

    def test_update_article(self):
        response = self.client.patch(
            f"/api/articles/{self.article.id}/",
            {"summary": "Обновленное описание"},
            format="json",
        )
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.article.refresh_from_db()
        self.assertEqual(self.article.summary, "Обновленное описание")

    def test_delete_article(self):
        response = self.client.delete(f"/api/articles/{self.article.id}/")
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(Article.objects.count(), 0)
