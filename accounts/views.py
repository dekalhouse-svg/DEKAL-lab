from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.shortcuts import render, redirect
from django.utils.http import url_has_allowed_host_and_scheme
from .forms import RegisterForm

def register_view(request):
    if request.user.is_authenticated:
        return redirect("dashboard")
    form = RegisterForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        user = form.save()
        login(request, user)
        return redirect("dashboard")
    return render(request, "accounts/register.html", {"form": form})

def login_view(request):
    if request.user.is_authenticated:
        return redirect("dashboard")
    error = None
    if request.method == "POST":
        identity = request.POST.get("identity", "").strip()
        password = request.POST.get("password", "")
        user_obj = User.objects.filter(email__iexact=identity).first() if "@" in identity else User.objects.filter(username__iexact=identity).first()
        username = user_obj.username if user_obj else identity
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            target = request.GET.get("next", "")
            if target and url_has_allowed_host_and_scheme(target, {request.get_host()}, require_https=request.is_secure()):
                return redirect(target)
            return redirect("dashboard")
        error = "Identifiants incorrects."
    return render(request, "accounts/login.html", {"error": error})

@login_required
def dashboard_view(request):
    return render(request, "accounts/dashboard.html")

@login_required
def logout_view(request):
    if request.method == "POST":
        logout(request)
        return redirect("home")
    return redirect("dashboard")


@login_required
def reconnaissance_view(request):
    return render(request, "accounts/reconnaissance.html")
