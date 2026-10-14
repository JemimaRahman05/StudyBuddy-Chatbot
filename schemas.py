from pydantic import BaseModel,Field
from typing import Literal


class SubjectSelection(BaseModel):
    subject: Literal["math", "english", "science"] = Field(
        description="Subject of the question"
    )

class TeacherAnswer(BaseModel):
    answer:str=Field(description="A simple explanation with example")

class SummaryOutput(BaseModel):
    summary:str=Field(description="Short summary of the question's topic")
    keywords:list[str]=Field(description="Some keywords on the topic")

class StudyResponse(BaseModel):
    subject:str
    answer:str
    summary:str
    keywords:list[str]