from .permissions import permissions


def role_permissions(request):
    return {"permissions": permissions(request)}
