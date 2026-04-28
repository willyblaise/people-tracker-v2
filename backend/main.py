from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from . import models, schemas, database
from fastapi import HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import or_
from sqlalchemy import func


app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # later restrict this
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

models.Base.metadata.create_all(bind=database.engine)

def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/")
def root():
    return {"message": "API with DB running"}

@app.post("/people", response_model=schemas.PersonOut)
def create_person(person: schemas.PersonCreate, db: Session = Depends(get_db)):
    db_person = models.Person(**person.dict())
    db.add(db_person)
    db.commit()
    db.refresh(db_person)
    return db_person

@app.get("/people", response_model=list[schemas.PersonOut])
def read_people(db: Session = Depends(get_db)):
    return db.query(models.Person).all()


@app.get("/people/search", response_model=list[schemas.PersonOut])
def search_people(query: str, db: Session = Depends(get_db)):
    results = db.query(models.Person).filter(
        or_(
            models.Person.first_name.ilike(f"%{query}%"),
            models.Person.last_name.ilike(f"%{query}%"),
            models.Person.email.ilike(f"%{query}%"),
            models.Person.phone_number.ilike(f"%{query}%"),
            models.Person.occupation.ilike(f"%{query}%"),
        )
    ).all()

    return results


@app.get("/stats")
def get_stats(db: Session = Depends(get_db)):
    results = (
        db.query(models.Person.occupation, func.count(models.Person.id))
        .group_by(models.Person.occupation)
        .all()
    )

    return {
        "occupation_counts": [
            {"occupation": occ if occ else "unknown", "count": count}
            for occ, count in results
        ]
    }

@app.delete("/people/{person_id}")
def delete_person(person_id: int, db: Session = Depends(get_db)):
    person = db.query(models.Person).filter(models.Person.id == person_id).first()

    if not person:
        raise HTTPException(status_code=404, detail="Person not found")

    db.delete(person)
    db.commit()

    return {"message": f"Person {person_id} deleted"}
