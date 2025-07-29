from datetime import datetime

from pydantic import BaseModel


class TestExpectedData(BaseModel):
    start_time: datetime
    end_time: datetime
    status_id: int
