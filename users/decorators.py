from functools import wraps
from django.shortcuts import render, redirect

from .permissions import get_user_role


def role_required(*roles):
    def decorator(view_func):
        @wraps(view_func)
        def _wrapped(request, *args, **kwargs):
            if not request.user.is_authenticated:
                return redirect("login")
            if get_user_role(request.user) not in roles:
                return render(request, "403.html", status=403)
            return view_func(request, *args, **kwargs)
        return _wrapped
    return decorator

