from django.contrib import messages
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect

from .forms import DoctorSignupForm, LoginForm

def signup_view(request):
    if request.method == "POST":
        form = DoctorSignupForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, "Account created successfully.")
            return redirect("dashboard")
    else:
        form = DoctorSignupForm()
    return render(request, "auth/signup.html", {"form": form})

def login_view(request):
    if request.method == "POST":
        form = LoginForm(request, data= request.POST)
        if form.is_valid():
            login(request, form.get_user())
            return redirect("dashboard")
        messages.error(request, "Invalid name or password")
    else:
        form = LoginForm()
    return render(request, "auth/login.html", {"form": form})
    
@login_required
def logout_view(request):
    logout(request)
    return redirect("login")
