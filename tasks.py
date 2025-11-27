import time
import requests
from flask import Blueprint, Response
from typing import List, Dict, Any
from models import Client, Task  # Ensure models are defined in models.py
from database import db_session  # Ensure a database session is set up
import os

toggl_api_url = "https://api.track.toggl.com/api/v8"
toggl_api_token = os.getenv("TOGGL_API_TOKEN")  # Use environment variable for API token

tasks_blueprint = Blueprint('tasks', __name__)

def fetch_inactive_clients() -> List[Client]:
    return db_session.query(Client).filter(Client.active == False).all()

def delete_client_from_toggl(client_id: str) -> None:
    response = requests.delete(f"{toggl_api_url}/clients/{client_id}", auth=(toggl_api_token, 'api_token'))
    if response.status_code != 200:
        raise Exception(f"Failed to delete client {client_id} from Toggl: {response.text}")

def fetch_active_clients() -> List[Client]:
    return db_session.query(Client).filter(Client.active == True).all()

def map_client_to_toggl(client: Client) -> Dict[str, Any]:
    return {
        "name": client.name,
        "wid": client.workspace_id,
        "currency": client.currency
    }

def create_or_update_client_in_toggl(client_data: Dict[str, Any]) -> None:
    response = requests.post(f"{toggl_api_url}/clients", json=client_data, auth=(toggl_api_token, 'api_token'))
    if response.status_code not in (200, 201):
        raise Exception(f"Failed to create/update client in Toggl: {response.text}")

def synchronize_clients() -> None:
    inactive_clients = fetch_inactive_clients()
    for client in inactive_clients:
        delete_client_from_toggl(client.toggl_id)
        time.sleep(1)  # Respect API rate limit

    active_clients = fetch_active_clients()
    for client in active_clients:
        client_data = map_client_to_toggl(client)
        create_or_update_client_in_toggl(client_data)
        time.sleep(1)  # Respect API rate limit

@tasks_blueprint.route('/sync_clients', methods=['POST'])
def sync_clients_endpoint() -> Response:
    try:
        synchronize_clients()
        return Response("{\"message\": \"Synchronization completed successfully.\"}", status=200, mimetype='application/json')
    except Exception as e:
        return Response(f"{\"error\": \"{str(e)}\"}", status=500, mimetype='application/json')

def delete_task_from_toggl(task_id: str) -> None:
    response = requests.delete(f"{toggl_api_url}/tasks/{task_id}", auth=(toggl_api_token, 'api_token'))
    if response.status_code != 200:
        raise Exception(f"Failed to delete task {task_id} from Toggl: {response.text}")

def create_task_in_toggl(task_data: Dict[str, Any]) -> None:
    response = requests.post(f"{toggl_api_url}/tasks", json=task_data, auth=(toggl_api_token, 'api_token'))
    if response.status_code not in (200, 201):
        raise Exception(f"Failed to create task in Toggl: {response.text}")

def task_exists_in_toggl(task_id: str) -> bool:
    response = requests.get(f"{toggl_api_url}/tasks/{task_id}", auth=(toggl_api_token, 'api_token'))
    return response.status_code == 200