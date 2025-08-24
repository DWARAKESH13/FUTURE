from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import user_passes_test
from django.contrib import messages
from accounts.models import CustomUser  # Update this import
from ideas.models import ProjectIdea, Category

def is_admin(user):
    return user.is_superuser

@user_passes_test(is_admin)
def admin_dashboard(request):
    total_users = CustomUser.objects.count()  # Update this reference
    total_ideas = ProjectIdea.objects.count()
    pending_ideas = ProjectIdea.objects.filter(status='pending')
    pending_approvals = pending_ideas.count()

    categories = Category.objects.all()
    users = CustomUser.objects.all()  # Update this reference

    # Search functionality
    search_query = request.GET.get('search', '')
    ideas = ProjectIdea.objects.filter(title__icontains=search_query)

    # Filtering and sorting logic
    if 'category' in request.GET and request.GET['category']:
        ideas = ideas.filter(category_id=request.GET['category'])
    if 'date' in request.GET:
        if request.GET['date'] == 'newest':
            ideas = ideas.order_by('-created_at')
        else:
            ideas = ideas.order_by('created_at')
    if 'rating' in request.GET:
        if request.GET['rating'] == 'highest':
            ideas = ideas.order_by('-overall_rating')
        else:
            ideas = ideas.order_by('overall_rating')
    if 'featured_rating' in request.GET:
        if request.GET['featured_rating'] == 'highest':
            ideas = ideas.order_by('-featured_rating')
        else:
            ideas = ideas.order_by('featured_rating')

    context = {
        'total_users': total_users,
        'total_ideas': total_ideas,
        'pending_approvals': pending_approvals,
        'pending_ideas': pending_ideas,
        'categories': categories,
        'ideas': ideas,
        'users': users,
        'search_query': search_query,
    }
    return render(request, 'dashboard/admin_dashboard.html', context)

@user_passes_test(is_admin)
def approve_idea(request, idea_id):
    idea = get_object_or_404(ProjectIdea, id=idea_id)
    idea.status = 'approved'
    idea.save()
    messages.success(request, 'Idea approved successfully!')
    return redirect('admin_dashboard')

@user_passes_test(is_admin)
def reject_idea(request, idea_id):
    idea = get_object_or_404(ProjectIdea, id=idea_id)
    idea.status = 'rejected'
    idea.save()
    messages.success(request, 'Idea rejected successfully!')
    return redirect('admin_dashboard')

@user_passes_test(is_admin)
def edit_idea(request, idea_id):
    # Add your edit logic here
    pass

@user_passes_test(is_admin)
def delete_idea(request, idea_id):
    idea = get_object_or_404(ProjectIdea, id=idea_id)
    idea.delete()
    messages.success(request, 'Idea deleted successfully!')
    return redirect('admin_dashboard')
