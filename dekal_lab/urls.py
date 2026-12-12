from django.contrib import admin
from django.urls import path, include
from django.http import HttpResponse, JsonResponse
from django.shortcuts import redirect
from django.contrib.auth.decorators import login_required

def home(request):
    if request.user.is_authenticated:
        return redirect("dashboard")
    return HttpResponse("""<!doctype html><html lang='fr'><head><meta charset='utf-8'><meta name='viewport' content='width=device-width, initial-scale=1'><title>DEKAL LAB</title><style>body{margin:0;background:#0b1220;color:#e5edf8;font:16px system-ui;display:grid;min-height:100vh;place-items:center}.card{max-width:680px;margin:24px;padding:36px;border:1px solid #26364f;border-radius:18px;background:#111d30}h1{color:#60a5fa;letter-spacing:.08em}p{line-height:1.7;color:#b8c7dc}a{display:inline-block;margin:8px 8px 0 0;padding:12px 18px;border-radius:9px;background:#2563eb;color:white;text-decoration:none}</style></head><body><main class='card'><h1>DEKAL LAB</h1><p>Laboratoire privé d’apprentissage pratique en cybersécurité. Les exercices seront accessibles uniquement aux participants autorisés.</p><a href='/accounts/register/'>Créer un compte</a><a href='/accounts/login/'>Se connecter</a></main></body></html>""")

def health(request):
    return JsonResponse({"status": "ok", "project": "DEKAL LAB"})

urlpatterns = [
    path("", home, name="home"),
    path("health/", health, name="health"),
    path("accounts/", include("accounts.urls")),
    path("academy/", include("training.urls")),
    path("admin/", admin.site.urls),
]
