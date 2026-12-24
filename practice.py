from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

notes = {1: "Shopping", 2: "Homework"}
@app.get("/notes/{note_id}")
def get_note(note_id: int):
    
    if note_id not in notes:
        raise HTTPException(status_code=404, detail=f"Note {note_id} not found")
    else:
        return {"id": note_id, "note": f"Note {note_id}: {notes[note_id]}"}

@app.get("/notes")
def full_list_notes():
    return {"notes": notes}

notes = {1: "Shopping", 2: "Homework"}
next_id = 3

@app.post("/notes", status_code=201)
def add_note(note: str):
    global next_id              # the variable that gets a new value
    new_id = next_id              # take the next free number
    notes[new_id] = note         # save the note under that number
    next_id = next_id+1             # move the counter forward by one
    return {"id": new_id, "note": note}

print(add_note("Gym"))
print(add_note("Call mom"))
print(notes)