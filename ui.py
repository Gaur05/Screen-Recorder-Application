import tkinter as tk
from threading import Thread
from recorder import start_recording, stop_recording

# Flag to track current recording state
is_recording = False


def start():
    """
    Triggered when Start button is clicked.
    Starts recording in a separate thread and updates UI.
    """
    global is_recording

    if not is_recording:
        is_recording = True

        # Update status label
        status_label.config(text="Recording...", fg="green")

        # Disable Start button and enable Stop button
        start_button.config(state="disabled")
        stop_button.config(state="normal")

        # Start recording in a separate thread (prevents UI freeze)
        # t = Thread(target=start_recording)
        # 30 sec per file
        # Change split_duration to change the video length here and not in recorder.py
        t = Thread(target=start_recording, kwargs={"split_duration": 300, "fps": 20})
        t.start()

def stop():
    """
    Triggered when Stop button is clicked.
    Stops recording and updates UI.
    """
    global is_recording

    if is_recording:
        stop_recording()
        is_recording = False

        # Update status label
        status_label.config(text="Stopped", fg="red")

        # Enable Start button and disable Stop button
        start_button.config(state="normal")
        stop_button.config(state="disabled")


# Create main window
root = tk.Tk()
root.title("Screen Recorder")
root.geometry("350x220")

# Set white background for entire window
root.configure(bg="white")

# Title label
title_label = tk.Label(
    root,
    text="Screen Recorder",
    font=("Arial", 18, "bold"),
    bg="white",     # background white
    fg="black"      # text black
)
title_label.pack(pady=15)

# Status label
status_label = tk.Label(
    root,
    text="Idle",
    font=("Arial", 12),
    bg="white",
    fg="black"
)
status_label.pack(pady=5)

# Frame to hold buttons (for better alignment)
button_frame = tk.Frame(root, bg="white")
button_frame.pack(pady=20)

# Start button
start_button = tk.Button(
    button_frame,
    text="Start",
    command=start,
    width=10,
    bg="white",      # white background
    fg="black",      # black text
    font=("Arial", 10, "bold"),
    relief="solid",  # border style
    cursor="hand2"
)
start_button.grid(row=0, column=0, padx=10)

# Stop button
stop_button = tk.Button(
    button_frame,
    text="Stop",
    command=stop,
    width=10,
    bg="white",
    fg="black",
    font=("Arial", 10, "bold"),
    relief="solid",
    state="disabled",  # disabled initially
    cursor="hand2"
)
stop_button.grid(row=0, column=1, padx=10)

# Footer label (optional small text at bottom)
footer_label = tk.Label(
    root,
    text="Screen Recorder App",
    font=("Arial", 8),
    bg="white",
    fg="black"
)
footer_label.pack(side="bottom", pady=5)

# Run the UI loop
root.mainloop()