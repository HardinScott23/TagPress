from rest_framework import serializers
from .models import Article, Tag


class TagSerializer(serializers.ModelSerializer):
    class Meta:
        model = Tag
        fields = ["id", "name", "slug", "description"]
        read_only_fields = ["id", "slug"]


class ArticleSerializer(serializers.ModelSerializer):
    tags = TagSerializer(many=True, read_only=True)
    tag_names = serializers.ListField(
        child=serializers.CharField(max_length=50),
        write_only=True,
        required=False,
        help_text="Список тегов, например: ['Python', 'Django']",
    )

    class Meta:
        model = Article
        fields = [
            "id",
            "title",
            "slug",
            "summary",
            "content",
            "author_name",
            "status",
            "tags",
            "tag_names",
            "created_at",
            "updated_at",
        ]
        read_only_fields = ["id", "slug", "tags", "created_at", "updated_at"]

    def validate_title(self, value: str) -> str:
        if len(value.strip()) < 5:
            raise serializers.ValidationError("Заголовок должен быть не короче 5 символов.")
        return value.strip()

    def validate_content(self, value: str) -> str:
        if len(value.strip()) < 20:
            raise serializers.ValidationError("Текст статьи должен быть не короче 20 символов.")
        return value.strip()

    @staticmethod
    def _clean_tag_names(tag_names: list[str]) -> list[str]:
        cleaned = []
        for name in tag_names:
            name = name.strip()
            if name and name.lower() not in [item.lower() for item in cleaned]:
                cleaned.append(name)
        return cleaned

    def _set_tags(self, article: Article, tag_names: list[str]) -> None:
        tags = []
        for name in self._clean_tag_names(tag_names):
            tag, _created = Tag.objects.get_or_create(name=name)
            tags.append(tag)
        article.tags.set(tags)

    def create(self, validated_data):
        tag_names = validated_data.pop("tag_names", [])
        article = Article.objects.create(**validated_data)
        self._set_tags(article, tag_names)
        return article

    def update(self, instance, validated_data):
        tag_names = validated_data.pop("tag_names", None)
        article = super().update(instance, validated_data)
        if tag_names is not None:
            self._set_tags(article, tag_names)
        return article
