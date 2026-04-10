
# To-Do List Sécurisée - Django 

Application web CRUD complète avec authentification renforcée et sécurité stricte par utilisateur.

# Fonctionnalités
## Authentification complète
Inscription sécurisée (/register/)
Connexion avec template custom (/login/)
 Déconnexion via navbar (POST + CSRF)

 ## CRUD Sécurisé
Lire : Publique (tous les utilisateurs)
Créer : Connecté uniquement
Modifier : Propriétaire uniquement
Supprimer : Propriétaire uniquement (403 sinon)

##  Interface moderne
Bootstrap 
Cartes avec badges statut
Boutons groupés Détails/Modifier/Supprimer

## 🛡️ Sécurité implémentée

```python
# Vues protégées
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

login_required sur Create/Update/Delete
Vérification owner == request.user
CSRF protection sur tous les formulaires
403 Forbidden si non autorisé

## stack technique

- Django 
- Python 3.13
- Bootstrap 
- SQLite 
- Environnement virtuel 

## Annaele Pierre etudiante en Genie informatique