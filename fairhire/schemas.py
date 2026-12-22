from pydantic import BaseModel, Field
from typing import List

class CandidateProfile(BaseModel):
    skills: List[str] = Field(default_factory=list)
    experience_years: float = 0
    education_level: str = "Not specified"
    degree_field: str = "Not specified"
    projects: List[str] = Field(default_factory=list)
    certifications: List[str] = Field(default_factory=list)
    relevant_experience_summary: str = ""

class ScreeningExplanation(BaseModel):
    strengths: List[str] = Field(default_factory=list)
    gaps: List[str] = Field(default_factory=list)
    explanation: str = ""

class FairnessExplanation(BaseModel):
    findings: List[str] = Field(default_factory=list)
    limitations: List[str] = Field(default_factory=list)
    conclusion: str = ""

class ScheduleExplanation(BaseModel):
    recommendation: str = ""
    reason: str = ""
