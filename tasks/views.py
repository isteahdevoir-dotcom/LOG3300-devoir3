from django.shortcuts import render
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib import messages
from django.http import Http404, HttpResponseForbidden
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from django import forms
from django.contrib.auth import logout
from django.shortcuts import redirect

from tasks.form import TaskForm

from .models import Task
from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm
from django.contrib import messages

def register(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            username = form.cleaned_data.get("username")
            messages.success(request, f"Compte créé pour {username} ! Connecte-toi maintenant.")
            return redirect("login")
    else:
        form = UserCreationForm()
    return render(request, "registration/register.html", {"form": form})


# READ (liste publique) — tout le monde peut voir
def task_list(request):
    tasks = Task.objects.all()
    return render(request, "tasks/task_list.html", {"tasks": tasks})

# READ DETAIL (details) — tout le monde peut voir
def task_detail(request, pk):
    task = get_object_or_404(Task, pk=pk)
    return render(request, "tasks/task_detail.html", {"task": task})

# CREATE — login obligatoire, lié à l'utilisateur
@login_required
def task_create(request):
    if request.method == "POST":
        form = TaskForm(request.POST)
        if form.is_valid():
            task = form.save(commit=False)
            task.owner = request.user  # lien propriétaire
            task.save()
            messages.success(request, "Tâche créée avec succès.")
            return redirect("task_list")
    else:
        form = TaskForm()
    return render(request, "tasks/task_form.html", {"form": form, "title": "Créer une tâche"})

# UPDATE — connecté + seulement les siennes
@login_required
def task_update(request, pk):
    task = get_object_or_404(Task, pk=pk)
    if task.owner != request.user:
        return HttpResponseForbidden("Vous ne pouvez pas modifier cette tâche.")

    if request.method == "POST":
        form = TaskForm(request.POST, instance=task)
        if form.is_valid():
            form.save()
            messages.success(request, "Tâche mise à jour.")
            return redirect("task_list")
    else:
        form = TaskForm(instance=task)
    return render(request, "tasks/task_form.html", {"form": form, "title": "Modifier la tâche"})

# DELETE — connecté + seulement les siennes
@login_required
def task_delete(request, pk):
    task = get_object_or_404(Task, pk=pk)
    if task.owner != request.user:
        return HttpResponseForbidden("Vous ne pouvez pas supprimer cette tâche.")

    if request.method == "POST":
        task.delete()
        messages.success(request, "Tâche supprimée.")
        return redirect("task_list")
    return render(request, "tasks/task_confirm_delete.html", {"task": task})


from django.contrib.auth import logout
from django.shortcuts import redirect

def logout_view(request):
    logout(request)
    return redirect("task_list")

def logout_view(request):
    if request.method == "POST" or request.method == "GET":  # ✅ accepte les deux
        logout(request)
        return redirect("task_list")
    return HttpResponseForbidden("Méthode non autorisée")