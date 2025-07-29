from enum import Enum


class ReportPhase(Enum):
    SETUP = "setup"
    CALL = "call"
    TEARDOWN = "teardown"
