from enum import Enum
from typing import List

from fastapi import FastAPI, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field


class JobStatus(str, Enum):
    APPLIED = "Applied"
    INTERVIEW = "Interview"
    OFFER = "Offer"
    REJECTED = "Rejected"


class JobCreate(BaseModel):
    company: str = Field(..., min_length=1)
    role: str = Field(..., min_length=1)
    status: JobStatus = JobStatus.APPLIED


class JobStatusUpdate(BaseModel):
    status: JobStatus


class Job(BaseModel):
    id: int
    company: str
    role: str
    status: JobStatus


app = FastAPI(title="Job Application Tracker API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

jobs: List[Job] = []
_next_id: int = 1


@app.get("/jobs", response_model=List[Job])
def list_jobs() -> List[Job]:
    """Return all tracked job applications."""
    return jobs


@app.post("/jobs", response_model=Job, status_code=status.HTTP_201_CREATED)
def create_job(payload: JobCreate) -> Job:
    """Create a new job application and append it to the in-memory list."""
    global _next_id
    company = payload.company.strip()
    role = payload.role.strip()
    if not company or not role:
        raise HTTPException(
            status_code=422,
            detail="Company and role must not be blank.",
        )

    job = Job(
        id=_next_id,
        company=company,
        role=role,
        status=payload.status,
    )
    _next_id += 1
    jobs.append(job)
    return job


@app.put("/jobs/{job_id}", response_model=Job)
def update_job_status(job_id: int, payload: JobStatusUpdate) -> Job:
    """Update the status of an existing job application."""
    for index, job in enumerate(jobs):
        if job.id == job_id:
            updated = job.model_copy(update={"status": payload.status})
            jobs[index] = updated
            return updated
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail=f"Job with id {job_id} not found.",
    )


@app.delete("/jobs/{job_id}")
def delete_job(job_id: int) -> dict:
    """Delete an existing job application by id."""
    for index, job in enumerate(jobs):
        if job.id == job_id:
            jobs.pop(index)
            return {"message": "Job deleted", "id": job_id}
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail=f"Job with id {job_id} not found.",
    )
