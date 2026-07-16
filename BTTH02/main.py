from fastapi import FastAPI, Depends, status
from sqlalchemy.orm import Session

import schemas
import service

from database import Base, engine, get_db

Base.metadata.create_all(bind=engine)

app = FastAPI()


@app.post("/clinics",status_code=status.HTTP_201_CREATED)
def create(clinic: schemas.ClinicCreate,db: Session = Depends(get_db)):
    return service.create_clinic(db,clinic)

@app.get("/clinics/{clinic_id}",response_model=schemas.ClinicDetailResponse)
def detail(clinic_id: int,db: Session = Depends(get_db)):
    return service.get_clinic(db,clinic_id)

@app.patch("/doctors/{doctor_id}")
def update(doctor_id: int,doctor: schemas.DoctorUpdate,db: Session = Depends(get_db)):
    return service.update_doctor(db,doctor_id,doctor)


@app.delete("/licenses/{license_id}")
def delete(license_id: int,db: Session = Depends(get_db)):
    return service.delete_license(db,license_id)