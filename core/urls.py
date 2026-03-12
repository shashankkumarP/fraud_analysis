from django.urls import path, include

urlpatterns = [
    path("risk/", include("risk_engine.urls")),
]