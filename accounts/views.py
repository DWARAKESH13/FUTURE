from django.shortcuts import render, redirect
from django.contrib.auth import login
from .forms import CustomUserCreationForm
from django.contrib.auth.views import LoginView, LogoutView

def register(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')  # Redirect to home page after registration
    else:
        form = CustomUserCreationForm()
    return render(request, 'accounts/register.html', {'form': form})

# Login view
class CustomLoginView(LoginView):
    template_name = 'accounts/login.html'

# Logout view
class CustomLogoutView(LogoutView):
    next_page = 'home'
    def get(self, request, *args, **kwargs):
        return self.post(request, *args, **kwargs)
