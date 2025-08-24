from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from ideas.forms import ProjectIdeaForm  # Ensure this import is added
from ideas.models import ProjectIdea  # Ensure the model import is correct

def home(request):
    if request.method == 'POST':
        form = ProjectIdeaForm(request.POST, request.FILES)
        if form.is_valid():
            idea = form.save(commit=False)
            idea.submitted_by = request.user
            idea.save()
            return redirect('home')
    else:
        form = ProjectIdeaForm()
    return render(request, 'core/home.html', {'form': form})

def submit_ideas(request):
    return render(request, 'core/submit_ideas.html')

@login_required
def profile(request):
    return render(request, 'core/profile.html')
