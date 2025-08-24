from django.urls import path
from .views import home, submit_ideas, profile

urlpatterns = [
    path('', home, name='home'),
    path('submit-ideas/', submit_ideas, name='submit_ideas'),
    path('profile/', profile, name='profile'),
]
