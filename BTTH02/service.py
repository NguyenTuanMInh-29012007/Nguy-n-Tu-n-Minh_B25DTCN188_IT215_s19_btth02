from sqlalchemy.orm import Session
from fastapi import HTTPException

import schemas
from models import Clinic, Doctor, License


def create_clinic(db: Session, clinic: schemas.ClinicCreate):
    new_clinic = Clinic(**clinic.model_dump())

    db.add(new_clinic)
    db.commit()
    db.refresh(new_clinic)

    return new_clinic

def get_clinic(db: Session, clinic_id: int):
    clinic = db.query(Clinic).filter( Clinic.id == clinic_id).first()

    if not clinic:
        raise HTTPException(404, "Clinic not found")

    return clinic




def update_doctor(db: Session,doctor_id: int,update_data: schemas.DoctorUpdate):
    doctor = db.query(Doctor).filter(Doctor.id == doctor_id).first()

    if not doctor:
        raise HTTPException(404, "Doctor not found")

    for key, value in update_data.model_dump(exclude_unset=True).items():
        setattr(doctor,key,value)

    db.commit()
    db.refresh(doctor)

    return doctor



def delete_license(db: Session,license_id: int):
    license = db.query(License).filter(License.id == license_id).first()

    if not license:
        raise HTTPException(404, "License not found")

    db.delete(license)
    db.commit()

    return {
        "message": "Delete successfully"
    }


