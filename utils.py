import os
from datetime import datetime


def generate_filename():
    """
    Generates a unique filename using current timestamp.
    Also ensures 'recordings' folder exists.
    """

    # Create 'recordings' folder if it doesn't exist
    if not os.path.exists("recordings"):
        os.makedirs("recordings")

    # Create timestamp (YYYY-MM-DD_HH-MM-SS)
    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")

    # Generate full file path
    filename = f"recordings/recording_{timestamp}.mp4"

    return filename