from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .catalog import MODULES
from .models import ModuleProgress

@login_required
def academy(request):
    completed = set(ModuleProgress.objects.filter(user=request.user).values_list("slug", flat=True))
    modules = [{**m, "completed": m["slug"] in completed} for m in MODULES]
    return render(request, "training/academy.html", {"modules": modules, "completed_count": len(completed), "total": len(MODULES)})

@login_required
def module_detail(request, slug):
    module = next((m for m in MODULES if m["slug"] == slug), None)
    if not module:
        return redirect("academy")
    completed = ModuleProgress.objects.filter(user=request.user, slug=slug).exists()
    result = None
    if request.method == "POST":
        answer = request.POST.get("answer", "").strip().lower().replace(" ", "")
        expected = module["answer"].lower().replace(" ", "")
        if answer == expected:
            ModuleProgress.objects.update_or_create(user=request.user, slug=slug)
            completed = True
            result = {"ok": True, "message": "Bonne réponse. Le module est validé.", "explain": module["explain"]}
        else:
            result = {"ok": False, "message": "Ce n'est pas encore la bonne réponse. Relis l'explication et réessaie.", "explain": ""}
    return render(request, "training/module.html", {"module": module, "completed": completed, "result": result})
