from django.urls import path
from . import views

urlpatterns = [
    path("", views.academy, name="academy"),
    path("<slug:slug>/", views.module_detail, name="module_detail"),
]
