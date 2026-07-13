from functools import wraps
from django.contrib import messages
from django.shortcuts import render, redirect

def doctor_role_required(*roles):
    def decorator(view_func):
        @wraps(view_func)
        def _wraped(request, *args, **kwargs):
            doctor = getattr(request.user, "doctor_profile", None)
            if not request.user_is_authenticated or doctor is None or doctor.role not in roles:
                messages.error(request, "You don't have permissions to access this page.")
                return redirect("dashboard")
            return view_func(request, *args, **kwargs)
        return _wraped
    return decorator