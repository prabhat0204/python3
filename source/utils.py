import logging
import re

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

def log_message(message):
    """
    Logs a message at the INFO level.

    Args:
        message (str): The message to be logged.
    """
    logging.info(message)

def clean_text_line(line):
    """
    Cleans a line of text by removing unwanted characters and normalizing whitespace.

    Args:
        line (str): The line of text to be cleaned.

    Returns:
        str: The cleaned line of text.
    """
    cleaned_line = re.sub(r'[^\w\s]', '', line)  # Remove unwanted characters
    cleaned_line = re.sub(r'\s+', ' ', cleaned_line).strip()  # Normalize whitespace
    return cleaned_line