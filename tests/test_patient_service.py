import pytest
from fastapi import HTTPException

from app.models.patient import Patient
from app.schemas.patient import PatientUpdate
from app.services.patient_service import PatientService


class FakePatientRepository:
    def __init__(self):
        self.patients = []

    def create(self, db, patient):
        patient.id = 1
        self.patients.append(patient)
        return patient

    def get_all(self, db):
        return self.patients

    def get_by_id(self, db, patient_id):
        return next((p for p in self.patients if p.id == patient_id), None)

    def update(self, db, patient):
        return patient

    def delete(self, db, patient):
        self.patients.remove(patient)

    def get_by_email(self, db, email):
        return next((p for p in self.patients if p.email == email), None)

    def get_by_phone(self, db, phone):
        return next((p for p in self.patients if p.phone == phone), None)


@pytest.fixture
def patient_service():
    service = PatientService()
    service.patient_repository = FakePatientRepository()
    return service


def test_get_patient_by_id_raises_not_found(patient_service):
    with pytest.raises(HTTPException) as exc_info:
        patient_service.get_patient_by_id(None, 99)

    assert exc_info.value.status_code == 404


def test_update_patient_updates_fields_and_preserves_uniqueness(patient_service):
    patient = Patient(
        first_name="Jane",
        last_name="Doe",
        age=30,
        gender="female",
        phone="1234567890",
        email="jane@example.com",
        address="Main Street",
    )
    patient.id = 1
    patient_service.patient_repository.patients.append(patient)

    updated = patient_service.update_patient(
        None,
        1,
        PatientUpdate(first_name="Janet", phone="0987654321"),
    )

    assert updated.first_name == "Janet"
    assert updated.phone == "0987654321"
