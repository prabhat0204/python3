from rest_framework import permissions

class IsAuthenticated(permissions.BasePermission):
    def has_permission(self, request, view):
        return request.user.is_authenticated

class IsAuthenticatedAndAuthorized(permissions.BasePermission):
    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.has_perm('app.soft_delete_permission')

class IsEditorWithApiKey(permissions.BasePermission):
    def has_permission(self, request, view):
        api_key = request.headers.get('API-Key')
        return api_key == 'valid_api_key' and request.user.role == 'editor'

class IsAdmin(permissions.BasePermission):
    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.is_admin

class IsStaff(permissions.BasePermission):
    def has_permission(self, request, view):
        return request.user.role == 'Staff'

class IsManagementOrAdmin(permissions.BasePermission):
    def has_permission(self, request, view):
        return request.user.role in ['management', 'admin']

class IsAdminOrProjectManager(permissions.BasePermission):
    def has_permission(self, request, view):
        return request.user.role in ['admin', 'project_manager']

class IsAuthorizedUser(permissions.BasePermission):
    def has_permission(self, request, view):
        return request.user.role in range(4, 7) and request.user.client_id == view.kwargs.get('client_id')

class IsClientDataAccessible(permissions.BasePermission):
    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.has_access_to_client_data(view.kwargs.get('client_id'))

class IsTaskUpdater(permissions.BasePermission):
    def has_permission(self, request, view):
        if not request.user.can_update_tasks:
            return False
        return True

class CustomPermissionsForDeletion(permissions.BasePermission):
    def has_permission(self, request, view):
        return request.user.has_perm('app.delete_schedule') or request.user.has_perm('app.delete_task')

class AuthorizationForAllocations(permissions.BasePermission):
    def has_permission(self, request, view):
        return request.user.has_perm('app.deallocate')

class SyncTasksViewPermissions(permissions.BasePermission):
    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.has_perm('app.sync_tasks')