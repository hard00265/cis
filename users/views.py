from django.contrib import messages
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.db.models import Q
from django.shortcuts import render, redirect, get_object_or_404

from .forms import DoctorSignupForm, LoginForm, UserAdminCreateForm, UserAdminChangeForm
from .decorators import role_required
from .permissions import ADMINISTRATOR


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
        form = LoginForm(request, data=request.POST)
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


@role_required(ADMINISTRATOR)
def user_list(request):
    query = request.GET.get("q", "").strip()
    users = User.objects.select_related("doctor_profile").order_by("-id")
    if query:
        users = users.filter(
            Q(username__icontains=query)
            | Q(email__icontains=query)
            | Q(first_name__icontains=query)
            | Q(last_name__icontains=query)
        )
    return render(request, "users/list.html", {"users": users, "query": query})


@role_required(ADMINISTRATOR)
def user_create(request):
    if request.method == "POST":
        form = UserAdminCreateForm(request.POST)
        if form.is_valid():
            user = form.save()
            messages.success(request, f"User {user.username} was created successfully.")
            return redirect("user_list")
    else:
        form = UserAdminCreateForm()
    return render(request, "users/form.html", {"form": form, "title": "Create User"})


@role_required(ADMINISTRATOR)
def user_update(request, pk):
    user = get_object_or_404(User.objects.select_related("doctor_profile"), pk=pk)
    if request.method == "POST":
        form = UserAdminChangeForm(request.POST, instance=user)
        if form.is_valid():
            user = form.save()
            messages.success(request, f"User {user.username} was updated.")
            return redirect("user_list")
    else:
        form = UserAdminChangeForm(instance=user)
    return render(request, "users/form.html", {"form": form, "title": f"Edit User: {user.username}", "target_user": user})


@role_required(ADMINISTRATOR)
def user_delete(request, pk):
    user = get_object_or_404(User, pk=pk)
    if request.user.pk == user.pk:
        messages.error(request, "You cannot delete your own active account.")
        return redirect("user_list")
    if request.method == "POST":
        username = user.username
        user.delete()
        messages.success(request, f"User {username} was deleted.")
        return redirect("user_list")
    return render(request, "users/delete.html", {"target_user": user})

