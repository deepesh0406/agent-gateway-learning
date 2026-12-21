import asyncio
import time


async def get_user(user_id: int) -> dict:
    if user_id == 2:
        raise Exception("User not found")
    print(f"[{time.perf_counter() - START:.1f}s] start user {user_id}")
    await asyncio.sleep(1)
    print(f"[{time.perf_counter() - START:.1f}s] finish user {user_id}")
    return {"id": user_id, "name": f"User {user_id}"}


async def main():
    list_of_coros = [get_user(i) for i in range(4)]
    results = await asyncio.gather(*list_of_coros, return_exceptions=True)
    print(results)


if __name__ == "__main__":
    START = time.perf_counter()
    asyncio.run(main())
    print(f"Took {time.perf_counter() - START:.1f}s")
