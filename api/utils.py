from django.core.mail import send_mail
import logging
from django.utils import timezone
from django.http import HttpResponse
import requests
import pandas as pd

logger = logging.getLogger(__name__)

def send_email_notification(project_id: str, report_data: dict):
    subject = f"Report Submission Confirmation for Project {project_id}"
    message = f"Report Summary: {report_data.get('summary')}\n\nReport Details: {report_data}"
    recipient_list = report_data.get('recipients', [])
    send_mail(subject, message, 'from@example.com', recipient_list)

def log_unauthorized_access(user: str, task_id: str):
    timestamp = timezone.now()
    logger.warning(f"Unauthorized access attempt by User ID: {user}, Task ID: {task_id}, Timestamp: {timestamp}")

def construct_task_detail_url(task_id: str) -> str:
    return f'/task/detail?id={task_id}'

def get_current_user_workspace() -> str:
    # Implementation to retrieve the current user's Toggl workspace
    try:
        response = requests.get('https://api.toggl.com/api/v8/me')
        response.raise_for_status()
        return response.json().get('data', {}).get('workspace_id', '')
    except requests.RequestException as e:
        logger.error(f"Error retrieving current user's workspace: {e}")
        raise

def fetch_user_data_from_toggl(workspace_id: str):
    try:
        response = requests.get(f'https://api.toggl.com/api/v8/workspaces/{workspace_id}/users')
        response.raise_for_status()
        return response.json()
    except requests.RequestException as e:
        logger.error(f"Error fetching user data from Toggl: {e}")
        raise

def map_user_data_to_local_structure(user_data: dict):
    try:
        df = pd.DataFrame(user_data)
        # Implementation to map user data using Pandas
        return df
    except Exception as e:
        logger.error(f"Error mapping user data: {e}")
        raise