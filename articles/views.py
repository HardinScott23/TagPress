from django.db.models import Q
from rest_framework import viewsets
from .models import Article, Tag
from .serializers import ArticleSerializer, TagSerializer


class ArticleViewSet(viewsets.ModelViewSet):
    serializer_class = ArticleSerializer

    def get_queryset(self):
        queryset = Article.objects.prefetch_related("tags").all()

        status_filter = self.request.query_params.get("status")
        if status_filter:
            queryset = queryset.filter(status=status_filter)

        tag_slug = self.request.query_params.get("tag")
        if tag_slug:
            queryset = queryset.filter(tags__slug=tag_slug).distinct()

        search = self.request.query_params.get("search")
        if search:
            queryset = queryset.filter(
                Q(title__icontains=search)
                | Q(summary__icontains=search)
                | Q(content__icontains=search)
                | Q(author_name__icontains=search)
                | Q(tags__name__icontains=search)
            ).distinct()

        allowed_ordering = {"title", "-title", "created_at", "-created_at", "updated_at", "-updated_at"}
        ordering = self.request.query_params.get("ordering", "-created_at")
        if ordering in allowed_ordering:
            queryset = queryset.order_by(ordering)

        return queryset


class TagViewSet(viewsets.ModelViewSet):
    queryset = Tag.objects.all()
    serializer_class = TagSerializer
