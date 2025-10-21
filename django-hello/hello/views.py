# ...existing code...
from django.shortcuts import render
import datetime
from .forms import NameForm

def index(request):
    today = datetime.datetime.now()
    hour = today.hour
    message = "Bonjour et Bienvenue chez ESOFT depuis la vue !"

    # Création d'une liste de tâches (à terme, cela viendra d'une base de données)
    tasks = [
        "Apprendre Django",
        "Créer un modèle de données",
        "Construire une API REST",
        "Déployer l'application"
    ]

    if request.method == 'POST':
        form = NameForm(request.POST)
        if form.is_valid():
            name = form.cleaned_data['name']
            if hour < 12:
                message = f"Bonjour, {name} !"
            else:
                message = f"Bonsoir, {name} !"
            form = NameForm()
    else:
        form = NameForm()

    return render(request, 'hello/index.html', {
        'message': message,
        'today': today,
        'form': form,
        'tasks': tasks,  # Ajout des tâches au contexte
    })