
from datetime import datetime

# Note class
class Note:
    def __init__(self, title: str, body: str):
        self.title = title
        self.body = body
        self.created_time = datetime.now()


# Store notes
notes: dict[int, Note] = {}


# Add note
def add_note(note_id: int, note: Note):
    notes[note_id] = note


# List notes
def list_notes():
    for note_id, note in notes.items():
        print(note_id, note.title, note.body, note.created_time)


# Delete note
def delete_note(note_id: int):
    if note_id in notes:
        del notes[note_id]
