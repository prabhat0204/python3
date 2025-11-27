from flask import request, jsonify
from your_application.models import UnauthorizedAccessLog
from your_application import db

class UnauthorizedAccessMiddleware:
    def __init__(self, app):
        self.app = app
        app.before_request(self.check_authorization)

    def check_authorization(self):
        if request.method == 'GET' and not self.is_authorized():
            self.log_attempt()
            return jsonify({"error": "Unauthorized access"}), 401

    def is_authorized(self) -> bool:
        # Implement your actual authorization logic here
        return False

    def log_attempt(self):
        log_entry = UnauthorizedAccessLog(
            uri=request.path,
            ip_address=request.remote_addr
        )
        try:
            db.session.add(log_entry)
            db.session.commit()
        except Exception as e:
            db.session.rollback()
            app.logger.error(f"Failed to log unauthorized access: {e}")