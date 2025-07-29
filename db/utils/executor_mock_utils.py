import datetime
import random
from typing import Dict

from db.config.shemas.db_updater import TestExpectedData
from db.enums.status_enum import TestStatusEnum


class ExecutorMockUtils:

    @staticmethod
    def execute(tests: list) -> Dict[int, TestExpectedData]:
        expected_data = {}

        for test in tests:
            start = datetime.datetime.now().replace(microsecond=0)
            end = start + datetime.timedelta(seconds=1)
            status = random.choice(list(TestStatusEnum))

            test.start_time = start
            test.end_time = end
            test.status_id = status.value

            expected_data[test.id] = TestExpectedData(
                start_time=start,
                end_time=end,
                status_id=status.value
            )

        return expected_data
