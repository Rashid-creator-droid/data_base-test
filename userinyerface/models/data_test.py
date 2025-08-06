from typing import Dict

from pydantic import BaseModel


class LanguageDialogConfig(BaseModel):
    dialog_title: str
    edit: str
    open_button: str


class DataTest(BaseModel):
    interest_selection_count: int
    os_language: Dict[str, LanguageDialogConfig]
    avatar_name: str
