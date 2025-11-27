from rest_framework.permissions import BasePermission

class IsEditorOrPublic(BasePermission):
    def has_permission(self, request, view):
        if request.user and request.user.is_authenticated:
            return request.user.is_editor
        return True

class IsAuthenticatedAndAuthorized(BasePermission):
    def has_permission(self, request, view):
        return request.user and request.user.is_authenticated