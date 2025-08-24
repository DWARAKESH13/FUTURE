from django.urls import path
from . import views

urlpatterns = [
    path('dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('approve/<int:idea_id>/', views.approve_idea, name='approve_idea'),
    path('reject/<int:idea_id>/', views.reject_idea, name='reject_idea'),
    path('edit/<int:idea_id>/', views.edit_idea, name='edit_idea'),
    path('delete/<int:idea_id>/', views.delete_idea, name='delete_idea'),
]
