from pydantic import BaseModel

class Paper(BaseModel):
    title: str
    abstract: str
    translated_abstract: str=""