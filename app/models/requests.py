# app/models/requests.py
from pydantic import BaseModel
from typing import Union

class CaseSearchRequest(BaseModel):
    state: Union[str, int]
    commission: Union[str, int]
    search_value: str
