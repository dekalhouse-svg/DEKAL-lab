from django.urls import path
from . import views
from .sqli_lab import sqli_lab

urlpatterns = [
    path("", views.academy, name="academy"),
    path("sqli/", sqli_lab, name="sqli_lab"),
    path("<slug:slug>/", views.module_detail, name="module_detail"),
]
