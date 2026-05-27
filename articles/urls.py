from rest_framework.routers import DefaultRouter
from .views import ArticleViewSet, TagViewSet

router = DefaultRouter()
router.register("articles", ArticleViewSet, basename="article")
router.register("tags", TagViewSet, basename="tag")

urlpatterns = router.urls
