from pydantic import BaseModel

class State(BaseModel):
    id: int
    name: str

class Commission(BaseModel):
    id: int
    name: str

class Case(BaseModel):
    case_number: str
    case_stage: str
    filing_date: str
    complainant: str
    complainant_advocate: str
    respondent: str
    respondent_advocate: str
    document_link: str
