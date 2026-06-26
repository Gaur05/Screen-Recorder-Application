# Import the recording function from recorder module
from recorder import start_recording

if __name__ == "__main__":
    print("Starting screen recording...")

    # Start recording for 10 seconds (for testing)
    # You can increase this later
    # start_recording(duration=10)
    
    # 25 seconds (for testing)
    
    # Change the duration, fps split_duration here.....(Don't change it in the recorder.py)
    start_recording(duration=25, split_duration=10)
    
    