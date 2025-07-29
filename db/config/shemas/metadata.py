from pydantic import BaseModel

class Metadata(BaseModel):
    project_id: int
    session_id: int