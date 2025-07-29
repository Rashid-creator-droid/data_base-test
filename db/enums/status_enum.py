from enum import Enum


class TestStatusEnum(int, Enum):
    PASSED = 1
    FAILED = 2
    SKIPPED = 3

    @classmethod
    def from_pytest_report(cls, rep) -> "TestStatusEnum":
        if rep.passed:
            return cls.PASSED
        if rep.failed:
            return cls.FAILED
        return cls.SKIPPED
