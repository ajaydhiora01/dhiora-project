from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from typing import List
from model import Details

app = FastAPI(title="Card Management System")

# ----------------------------------
# CORS Configuration (Frontend Access)
# ----------------------------------
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],   # allow all origins (ok for development)
    allow_methods=["*"],
    allow_headers=["*"],
)

# ----------------------------------
# Serve Frontend Folder
# ----------------------------------
app.mount("/frontend", StaticFiles(directory="frontend"), name="frontend")

# ----------------------------------
# In-memory Data Store
# ----------------------------------
details_db: List[Details] = [
    Details(
        name="Ajay Kumar",
        age=22,
        aadhar="1234-5678-9012",
        legacy_id=101,
        card_type="Debit",
        status="Active"
    ),
    Details(
        name="Ravi Teja",
        age=25,
        aadhar="2345-6789-0123",
        legacy_id=102,
        card_type="Credit",
        status="Blocked"
    ),
    Details(
        name="Suresh Reddy",
        age=30,
        aadhar="3456-7890-1234",
        legacy_id=103,
        card_type="Prepaid",
        status="Active"
    )
]

# ----------------------------------
# Routes
# ----------------------------------

@app.get("/")
def home():
    return {"message": "Welcome to the FastAPI Card Management System"}


@app.get("/details", response_model=List[Details])
def get_all_details():
    return details_db


@app.post("/details", response_model=Details)
def add_details(details: Details):
    details_db.append(details)
    return details


@app.put("/details/{legacy_id}", response_model=Details)
def update_details(legacy_id: int, updated_details: Details):
    for index, record in enumerate(details_db):
        if record.legacy_id == legacy_id:
            details_db[index] = updated_details
            return updated_details

    raise HTTPException(
        status_code=404,
        detail="Record with given Legacy ID not found"
    )


@app.delete("/details/{legacy_id}")
def delete_details(legacy_id: int):
    for index, record in enumerate(details_db):
        if record.legacy_id == legacy_id:
            details_db.pop(index)
            return {"message": "Record deleted successfully"}

    raise HTTPException(
        status_code=404,
        detail="Record with given Legacy ID not found"
    )
