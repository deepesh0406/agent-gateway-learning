# from datetime import datetime


# class Note:
#     def __init__(self, title: str, body: str) -> None:
#         self.title = title
#         self.body = body
#         self.created_time = datetime.now()


# notes: dict[int, Note] = {}


# def add_note(note_id: int, note: Note) -> None:
#     notes[note_id] = note


# def list_notes() -> list[Note]:
#     return list(notes.values())


# def delete_note(note_id: int) -> None:
#     if note_id in notes:
#         del notes[note_id]


# if __name__ == "__main__":
#     add_note(1, Note("Day 1", "Learned Git and GitHub."))
#     add_note(2, Note("Day 2", "Learned Python classes and dict storage."))
#     for note in list_notes():
#         print(note.title, note.body, note.created_time)
#     delete_note(2)
#     for note in list_notes():
#         print(note.title, note.body, note.created_time)

import asyncio
import time

def call_api(url):
    print(f"calling api for image --{url}")
    time.sleep(3)
    print(f"received api response for --{url}")

def download_image(name:str)->None:
    print(f"starting doenload")
    call_api(f"images.com/doewnload/{name}")
    print(f"done download ---{name}")

start = time.time()

download_image("image-1.jpg")
download_image("image-2.jpg")

print("total time taken", time.time() - start)