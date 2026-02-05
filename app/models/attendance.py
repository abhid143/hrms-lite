from sqlalchemy import Column, Integer, String, Date, ForeignKey
from app.core.database import Base

class Attendance(Base):
    __tablename__ = "attendance"

    id = Column(Integer, primary_key=True, index=True)
    employee_id = Column(String, ForeignKey("employees.employee_id"))
    date = Column(Date, nullable=False)
    status = Column(String, nullable=False)
