from flask_principal import Permission, RoleNeed, UserNeed

class CustomPermissions:
    def __init__(self):
        self.default_permission = Permission(RoleNeed('user'))
        self.admin_permission = Permission(RoleNeed('admin'))
        self.editor_permission = Permission(RoleNeed('editor'))

    def can_access_admin(self, user):
        return self.admin_permission.can() if user.has_role('admin') else False

    def can_edit_content(self, user):
        return self.editor_permission.can() if user.has_role('editor') else False

    def can_view_content(self, user):
        return self.default_permission.can() if user.is_authenticated else False

permissions = CustomPermissions()