# ...existing code...
from django.shortcuts import render
import datetime
from .forms import NameForm

def index(request):
    today = datetime.date.today()
    message = "Bonjour et Bienvenue chez ESOFT depuis la vue !"  # message par défaut

    if request.method == 'POST':
        form = NameForm(request.POST)
        if form.is_valid():
            name = form.cleaned_data['name']
            message = f"Bonjour, {name} !"
            form = NameForm()  # remet le formulaire vide après soumission réussie
    else:
        form = NameForm()

    return render(request, 'hello/index.html', {
        'message': message,
        'today': today,
        'form': form,
    })
# ...existing code...