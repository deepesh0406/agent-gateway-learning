import os

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from sqlalchemy import create_engine, select
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, Session

app = FastAPI()


# --- Database ---

class Base(DeclarativeBase):
    pass


class Note(Base):
    __tablename__ = "notes"

    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str]
    content: Mapped[str]


engine = create_engine(os.environ["DATABASE_URL"])
Base.metadata.create_all(engine)


# --- Request body ---

class NoteCreate(BaseModel):
    title: str
    content: str


# --- Old in-memory storage (we replace this next) ---


# --- Routes ---

@app.get("/notes/{note_id}")
def get_note(note_id: int):
    with Session(engine) as session:
        note = session.get(Note, note_id)
        if note is None:
            raise HTTPException(status_code=404, detail=f"Note {note_id} not found")
        return {"id": note.id, "title": note.title, "content": note.content}

@app.get("/notes")
def full_list_notes():
    with Session(engine) as session:
        all_notes = session.scalars(select(Note)).all()
        return {"notes": [{"id": n.id, "title": n.title, "content": n.content} for n in all_notes]}


@app.post("/notes", status_code=201)
def add_note(note: NoteCreate):
    with Session(engine) as session:
        new_note = Note(title=note.title, content=note.content)
        session.add(new_note)
        session.commit()
        return {"id": new_note.id, "title": new_note.title, "content": new_note.content}

@app.delete("/notes/{note_id}", status_code=200)
def delete_note(note_id: int):
    with Session(engine) as session:
        note = session.get(Note, note_id)
        if note is None:
            raise HTTPException(status_code=404, detail=f"Note {note_id} not found")
        session.delete(note)
        session.commit()
        return {"message": f"Note {note_id} deleted"}