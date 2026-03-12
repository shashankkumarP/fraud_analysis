from django.urls import path
from .views import score_transaction

urlpatterns = [
    path("score/", score_transaction),
]
