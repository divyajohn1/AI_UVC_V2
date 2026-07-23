from enum import Enum

class UVCState(Enum):
    IDLE = 0
    PRECHECK = 1
    COUNTDOWN = 2
    DISINFECTING = 3
    MONITORING = 6
    EMERGENCY_STOP = 7
    COMPLETE = 8