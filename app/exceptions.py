from flask import jsonify

class ClientNotFound(Exception):
    def __init__(self, client_id: str):
        self.client_id = client_id
        super().__init__(f"Client with ID {client_id} not found.")

class ProjectNotFound(Exception):
    def __init__(self, project_id: str):
        self.project_id = project_id
        super().__init__(f"Project with ID {project_id} not found.")

class InvalidInput(Exception):
    def __init__(self, message: str):
        self.message = message
        super().__init__(message)

def handle_exception(error: Exception):
    if isinstance(error, ClientNotFound):
        return jsonify({"error": str(error)}), 404
    elif isinstance(error, ProjectNotFound):
        return jsonify({"error": str(error)}), 404
    elif isinstance(error, InvalidInput):
        return jsonify({"error": str(error)}), 400
    return jsonify({"error": "An unexpected error occurred."}), 500