import cv2
import numpy as np
import time
import os
from datetime import datetime
from mss import mss
from utils import generate_filename
from db import insert_recording

# Global flag to control recording state
# When False → recording stops safely
is_recording = False


def start_recording(split_duration=10, fps=15):
    """
    Starts continuous screen recording and splits video into time-based chunks.
    Each chunk's metadata is stored in PostgreSQL.
    """

    global is_recording
    is_recording = True  # Start recording loop

    # ---------------- SCREEN CAPTURE SETUP ----------------
    # mss() is used for fast screen grabbing
    sct = mss()

    # Select primary monitor (full screen)
    monitor = sct.monitors[1]

    # Get screen resolution
    screen_width = monitor["width"]
    screen_height = monitor["height"]

    # ---------------- VIDEO CONFIGURATION ----------------
    # mp4 codec for video writing
    fourcc = cv2.VideoWriter_fourcc(*"mp4v")

    print("Recording started...")

    # ---------------- INITIAL VIDEO FILE ----------------
    # Generate first video file name
    filename = generate_filename()

    # Create VideoWriter object
    out = cv2.VideoWriter(filename, fourcc, fps, (screen_width, screen_height))

    # Track start time of current video chunk
    file_start_time = time.time()

    # ---------------- MAIN RECORDING LOOP ----------------
    while is_recording:

        # Capture screen frame
        img = sct.grab(monitor)

        # Convert raw image to numpy array
        frame = np.array(img)

        # Convert BGRA format (mss) → BGR format (OpenCV compatible)
        frame = cv2.cvtColor(frame, cv2.COLOR_BGRA2BGR)

        # Write frame into current video file
        out.write(frame)

        # ---------------- TIME-BASED SPLITTING LOGIC ----------------
        # If current chunk exceeds split duration
        if time.time() - file_start_time >= split_duration:

            # Close current video file
            out.release()
            print(f"Saved file: {filename}")

            # Get file size in bytes
            file_size = os.path.getsize(filename)

            # Calculate actual duration of this chunk
            duration = round(time.time() - file_start_time, 2)

            # ---------------- METADATA CREATION ----------------
            metadata = {
                "file_name": os.path.basename(filename),
                "file_path": filename,
                "duration": duration,
                "fps": fps,
                "resolution": f"{screen_width}x{screen_height}",
                "file_size": file_size,
                "status": "completed",
                "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            }

            # Insert metadata into PostgreSQL database
            insert_recording(metadata)

            # ---------------- START NEW VIDEO FILE ----------------
            filename = generate_filename()
            out = cv2.VideoWriter(filename, fourcc, fps, (screen_width, screen_height))

            # Reset timer for next chunk
            file_start_time = time.time()

    # ---------------- STOP RECORDING HANDLING ----------------

    # Release last video file safely
    out.release()
    print(f"Saved file: {filename}")

    # Get final file size
    file_size = os.path.getsize(filename)

    # Calculate final chunk duration
    duration = round(time.time() - file_start_time, 2)

    # Final metadata for last file
    metadata = {
        "file_name": os.path.basename(filename),
        "file_path": filename,
        "duration": duration,
        "fps": fps,
        "resolution": f"{screen_width}x{screen_height}",
        "file_size": file_size,
        "status": "completed",
        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }

    # Insert final record into PostgreSQL
    insert_recording(metadata)

    # Clean up OpenCV windows (safety step)
    cv2.destroyAllWindows()

    print("Recording stopped.")


def stop_recording():
    """
    Stops the recording loop safely by updating global flag.
    """
    global is_recording
    is_recording = False