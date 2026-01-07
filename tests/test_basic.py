import pytest
from core.validators import PatientInfo
from datetime import datetime

def test_patient_info_valid():
    data = {
        "name": "Jane Doe",
        "age": 30,
        "gender": "Female",
        "admission_date": datetime(2023, 1, 1),
        "discharge_date": datetime(2023, 1, 5)
    }
    patient = PatientInfo(**data)
    assert patient.name == "Jane Doe"

def test_patient_info_invalid_age():
    data = {
        "name": "Old Man",
        "age": 200,
        "gender": "Male",
        "admission_date": datetime(2023, 1, 1)
    }
    with pytest.raises(ValueError, match="Age must be between 0 and 150"):
        PatientInfo(**data)

def test_patient_info_invalid_dates():
    data = {
        "name": "Time Traveler",
        "age": 30,
        "gender": "Male",
        "admission_date": datetime(2023, 1, 5),
        "discharge_date": datetime(2023, 1, 1)
    }
    with pytest.raises(ValueError, match="Discharge date cannot be before admission date"):
        PatientInfo(**data)
