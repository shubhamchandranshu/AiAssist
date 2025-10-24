# stop_flag.py
import threading

# Global stop event shared across all modules
stop_event = threading.Event()
