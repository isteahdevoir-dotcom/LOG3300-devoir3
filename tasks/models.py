from django.db import models
from django.contrib.auth.models import User
# Create your models here.
class Task(models.Model):
    title = models.CharField("Titre", max_length=200)
    description = models.TextField("Description", blank=True)
    due_date = models.DateField("Date d'échéance", null=True, blank=True)
    completed = models.BooleanField("Terminé ?", default=False)
    owner = models.ForeignKey(User, on_delete=models.CASCADE)

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = "Tâche"
        verbose_name_plural = "Tâches"
