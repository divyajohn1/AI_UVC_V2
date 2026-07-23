import time

class TimerManager:
    def __init__(self):
        self.duration_seconds = 0.0
        self.start_time = None

    def start_timer(self, duration_seconds: float):
        self.duration_seconds = float(duration_seconds)
        self.start_time = time.time()

    def stop_timer(self):
        self.start_time = None

    def reset_timer(self):
        self.start_time = None
        self.duration_seconds = 0.0

    def get_elapsed_time(self):
        if self.start_time is not None:
            return time.time() - self.start_time
        return 0.0

    def get_remaining_time(self):
        if self.start_time is None:
            return 0.0
        remaining = self.duration_seconds - (time.time() - self.start_time)
        return max(0.0, remaining)

    def expired(self):
        return self.start_time is not None and self.get_remaining_time() <= 0.0