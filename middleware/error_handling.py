import logging
from flask import jsonify, request
from werkzeug.exceptions import HTTPException

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def error_handling_middleware(app):
    @app.errorhandler(Exception)
    def handle_exception(e):
        if isinstance(e, HTTPException):
            response = e.get_response()
            response.data = jsonify({"error": e.name, "message": e.description}).get_data()
            response.content_type = "application/json"
            return response

        logger.error(f"Unhandled Exception: {str(e)}", exc_info=True)
        return jsonify({"error": "Internal Server Error", "message": "An unexpected error occurred."}), 500

    @app.errorhandler(401)
    def handle_unauthorized(e):
        logger.warning(f"Unauthorized access attempt: {request.url} - {request.method}")
        return jsonify({"error": "Unauthorized", "message": "You do not have permission to access this resource."}), 401

    @app.errorhandler(403)
    def handle_forbidden(e):
        return jsonify({"error": "Forbidden", "message": "You do not have permission to perform this action."}), 403

    @app.errorhandler(404)
    def handle_not_found(e):
        return jsonify({"error": "Not Found", "message": "The requested resource was not found."}), 404

    return app