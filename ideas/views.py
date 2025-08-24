from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import ProjectIdeaForm
from .models import ProjectIdea

@login_required
def submit_idea(request):
    if request.method == 'POST':
        form = ProjectIdeaForm(request.POST, request.FILES)
        if form.is_valid():
            idea = form.save(commit=False)
            idea.submitted_by = request.user
            if 'save_draft' in request.POST:
                idea.status = 'draft'  # Assuming you have a status field in the model
                messages.success(request, 'Idea saved as draft!')
            elif 'submit' in request.POST:
                idea.status = 'submitted'
                messages.success(request, 'Idea submitted successfully!')
            idea.save()
            return redirect('home')
    else:
        form = ProjectIdeaForm()
    return render(request, 'ideas/submit_idea.html', {'form': form})
