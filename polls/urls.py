from django.urls import path,include
from . import views
from . import api_views, views
from rest_framework.routers import DefaultRouter

router = DefaultRouter()
router.register("questions", api_views.QuestionViewSet, basename="api-question")
router.register("choices", api_views.ChoiceViewSet, basename="api-choice")

app_name = "polls"
urlpatterns = [
    path("", views.IndexView.as_view(), name="index"),
    path("<int:pk>/", views.DetailView.as_view(), name="detail"),
    path("<int:pk>/results/", views.ResultsView.as_view(), name="results"),
    path("<int:question_id>/vote/", views.vote, name="vote"),
    path("api/", include(router.urls)),
]
