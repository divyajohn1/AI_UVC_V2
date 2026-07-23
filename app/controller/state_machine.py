import time

from app.controller.states import UVCState
from app.controller.timer_manager import TimerManager

class StateMachine:

    def __init__(self, countdown_duration=3.0):
        self.state = UVCState.IDLE
        self.timer = TimerManager()
        self.countdown_duration = float(countdown_duration)

    def set_state(self, new_state, countdown_seconds=None):
        print(f"{self.state.name} -> {new_state.name}")
        self.state = new_state

        if new_state == UVCState.COUNTDOWN:
            duration = float(countdown_seconds) if countdown_seconds is not None else self.countdown_duration
            self.timer.start_timer(duration)
        else:
            self.timer.stop_timer()

    def update(self):
        if self.state == UVCState.COUNTDOWN and self.timer.expired():
            print("Countdown completed, moving to DISINFECTING")
            self.set_state(UVCState.DISINFECTING)

    def run_cycle(self):
        print("Starting UVC disinfection system")
        self.set_state(UVCState.PRECHECK)
        time.sleep(1)
        print("Precheck complete")

        self.set_state(UVCState.COUNTDOWN)
        while self.state == UVCState.COUNTDOWN:
            remaining = self.timer.get_remaining_time()
            print(f"Countdown remaining: {remaining:.2f} seconds")
            time.sleep(1)
            self.update()

        self.set_state(UVCState.DISINFECTING)
        time.sleep(2)
        self.set_state(UVCState.MONITORING)
        time.sleep(2)
        self.set_state(UVCState.COMPLETE)
        print("UVC disinfection system complete")

    def get_state(self):
        return self.state
    