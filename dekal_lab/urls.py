from django.contrib import admin
from django.urls import path
from django.http import HttpResponse, JsonResponse


def home(request):
    return HttpResponse("""<!doctype html><html lang='fr'><head><meta charset='utf-8'><meta name='viewport' content='width=device-width, initial-scale=1'><title>DEKAL LAB</title><style>body{margin:0;background:#0b1220;color:#e5edf8;font:16px system-ui;display:grid;min-height:100vh;place-items:center}.card{max-width:680px;margin:24px;padding:36px;border:1px solid #26364f;border-radius:18px;background:#111d30}h1{letter-spacing:.08em;color:#60a5fa}p{line-height:1.7;color:#b8c7dc}.tag{display:inline-block;padding:7px 12px;border-radius:20px;background:#172e4d;color:#93c5fd;font-size:13px}</style></head><body><main class='card'><span class='tag'>OFFENSIVE SECURITY TRAINING</span><h1>DEKAL LAB</h1><p>Laboratoire privé d’apprentissage en cybersécurité. L’environnement est en cours de préparation.</p><p>Les exercices vulnérables seront isolés, contrôlés et accessibles uniquement aux participants autorisés.</p></main></body></html>""")


def health(request):
    return JsonResponse({"status": "ok", "project": "DEKAL LAB"})

urlpatterns = [
    path("", home, name="home"),
    path("health/", health, name="health"),
    path("admin/", admin.site.urls),
]
