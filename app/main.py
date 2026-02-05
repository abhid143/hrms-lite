from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from app.core.database import Base, engine
from app.routers import employee, attendance

# Create DB tables
Base.metadata.create_all(bind=engine)

# Initialize FastAPI app
app = FastAPI(title="HRMS Lite")

# Templates & Static files
templates = Jinja2Templates(directory="app/templates")
app.mount("/static", StaticFiles(directory="app/static"), name="static")

# Include API routers
app.include_router(employee.router)
app.include_router(attendance.router)

# Home page → Employee Management
@app.get("/")
def employees_page(request: Request):
    return templates.TemplateResponse(
        "employees.html",
        {"request": request}
    )

# Attendance page
@app.get("/attendance-page")
def attendance_page(request: Request):
    return templates.TemplateResponse(
        "attendance.html",
        {"request": request}
    )
