from pydantic import BaseModel, Field, field_validator
from typing import Optional, List
from datetime import datetime

class PatientInfo(BaseModel):
    name: str
    age: int
    gender: str = Field(pattern=r"^(Male|Female)$")
    admission_date: datetime
    discharge_date: Optional[datetime] = None

    @field_validator('age')
    def check_age(cls, v):
        if v < 0 or v > 150:
            raise ValueError('Age must be between 0 and 150')
        return v

    @field_validator('discharge_date')
    def check_dates(cls, v, info):
        if v and info.data.get('admission_date') and v < info.data['admission_date']:
            raise ValueError('Discharge date cannot be before admission date')
        return v

class MedicalRecord(BaseModel):
    patient: PatientInfo
    diagnosis: List[str]
    procedures: List[str]
