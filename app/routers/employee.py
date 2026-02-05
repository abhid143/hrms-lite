from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.core.database import SessionLocal
from app.models.attendance import Attendance
from app.models.employee import Employee
from app.schemas.employee import EmployeeCreate

router = APIRouter(prefix="/employees", tags=["Employees"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/")
def create_employee(emp: EmployeeCreate, db: Session = Depends(get_db)):
    existing = db.query(Employee).filter(Employee.employee_id == emp.employee_id).first()
    if existing:
        raise HTTPException(status_code=409, detail="Employee already exists")

    employee = Employee(**emp.dict())
    db.add(employee)
    db.commit()
    return {"message": "Employee created"}

@router.get("/")
def list_employees(db: Session = Depends(get_db)):
    return db.query(Employee).all()

@router.delete("/{employee_id}")
def delete_employee(employee_id: str, db: Session = Depends(get_db)):
    emp = db.query(Employee).filter(Employee.employee_id == employee_id).first()
    if not emp:
        raise HTTPException(status_code=404, detail="Employee not found")

    # 🔥 delete attendance first
    db.query(Attendance).filter(
        Attendance.employee_id == employee_id
    ).delete()

    # 🔥 then delete employee
    db.delete(emp)
    db.commit()

    return {"message": "Employee and attendance deleted successfully"}

