from enum import Enum

class SessionStatus(Enum):
    ACTIVE = "ACTIVE"
    ENDED_WIN = "ENDED_WIN"
    ENDED_LOSS = "ENDED_LOSS"
    MANUAL_END = "MANUAL_END"