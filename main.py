from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

notes = {
    1: {"title": "Shopping", "content": "Buy groceries"},
    2: {"title": "Homework", "content": "Finish the assignment"},
}
@app.get("/notes/{note_id}")
def get_note(note_id: int):
    
    if note_id not in notes:
        raise HTTPException(status_code=404, detail=f"Note {note_id} not found")
    else:
        return {
            "id": note_id,
            "title": notes[note_id]["title"],
            "content": notes[note_id]["content"],
        }

@app.get("/notes")
def full_list_notes():
    return {"notes": [{"id": note_id, "title": note["title"], "content": note["content"]} for note_id, note in notes.items()]}


next_id = 3



class NoteCreate(BaseModel):
    title: str
    content: str

@app.post("/notes", status_code=201)
def add_note(note: NoteCreate):
    global next_id              # the variable that gets a new value
    new_id = next_id              # take the next free number
    notes[new_id] = {"title": note.title, "content": note.content}         # save the note under that number
    next_id = next_id+1             # move the counter forward by one
    return {"id": new_id, "title": note.title, "content": note.content}

@app.delete("/notes/{note_id}", status_code=200)
def delete_note(note_id: int):
    if note_id not in notes:
        raise HTTPException(status_code=404, detail=f"Note {note_id} not found")
    else:
        del notes[note_id]
        return {"message": f"Note {note_id} deleted"}