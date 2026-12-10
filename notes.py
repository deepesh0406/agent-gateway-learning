# # from datetime import datetime


# # class Note:
# #     def __init__(self, title: str, body: str) -> None:
# #         self.title = title
# #         self.body = body
# #         self.created_time = datetime.now()


# # notes: dict[int, Note] = {}


# # def add_note(note_id: int, note: Note) -> None:
# #     notes[note_id] = note


# # def list_notes() -> list[Note]:
# #     return list(notes.values())


# # def delete_note(note_id: int) -> None:
# #     if note_id in notes:
# #         del notes[note_id]


# # if __name__ == "__main__":
# #     add_note(1, Note("Day 1", "Learned Git and GitHub."))
# #     add_note(2, Note("Day 2", "Learned Python classes and dict storage."))
# #     for note in list_notes():
# #         print(note.title, note.body, note.created_time)
# #     delete_note(2)
# #     for note in list_notes():
# #         print(note.title, note.body, note.created_time)
        
# import asyncio
# import time

# # I/O Bound task without async

# async def call_api(url): #coroutine
#     print(f"calling api for image --{url}")
#     await asyncio.sleep(3) # now it is a non-blocking call, it will not block the event loop and will allow other tasks to run while waiting for the sleep to complete
#     print(f"received api response for --{url}")

# # Blocking Code or Sequential Code or Synchronous Code without async

# async def download_image(name:str)->None: # coroutine
#     print(f"starting download")
#     api_coroutine = call_api(f"images.com/download/{name}") # coroutine object
#     await api_coroutine #   awaiting for the coroutine to complete, it will not block the event loop and will allow other tasks to run while waiting for the api_coroutine to complete
#     print(f"done download ---{name}")

# async def main(): # coroutine
#     start = time.time()

#     corout1 = download_image("image-1.jpg") # coroutine object
#     corout2 = download_image("image-2.jpg") # coroutine object


#     task1 = asyncio.create_task(corout1) # created a task and scheduled the coroutine to run in the event loop
#     task2 = asyncio.create_task(corout2) # schedule the coroutine to run in the event loop


#     await task1
#     await task2
#     print("total time taken", time.time() - start)

# asyncio.run(main())

import asyncio
import time 

async def get_user(user_id):
    if user_id == 2:
        raise Exception("User not found")
    print(f"[{time.perf_counter()- START:.1f}s] start user {user_id}")
    await asyncio.sleep(1)
    print(f"[{time.perf_counter()- START:.1f}s] finish user {user_id}")
    return {"id": user_id, "name": f"User {user_id}"}

async def main():

    # coro1 = get_user(1)
    # coro2 = get_user(2)

    # await get_user(1)
    # await get_user(2)
    # task1 = asyncio.create_task(get_user(1))
    # task2 = asyncio.create_task(get_user(2))

    # user_list = [ asyncio.create_task(get_user(i)) for i in range(15)]

    # results = []
    # for task in user_list:
    #     result =await task
    #     results.append(result)
    # print(results)


    # # await task1
    # # await task2


    list_of_coros = [get_user(i) for i in range(4)]
    results = await asyncio.gather(*list_of_coros, return_exceptions=True)
    print(results)



START = time.perf_counter()
asyncio.run(main())
print(f" Took {time.perf_counter() - START:.1f}s")