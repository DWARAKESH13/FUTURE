from django.urls import path
from .views import submit_idea

urlpatterns = [
    path('submit/', submit_idea, name='submit_idea'),
]
