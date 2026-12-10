# Learning log

## Day 1
- Learned Git is local version control, GitHub is the remote host for sharing it.
- Learned git commit saves a snapshot locally, git push sends it to GitHub.
- Learned to work on a branch and merge with a PR instead of committing straight to main.
- Set up the repo agent-gateway-learning and added LEARNING.md.

## Day 2
- Learned venv: each project gets its own environment so packages do not clash.
- Built a Note class with title, body, and created_time, using self and __init__.
- Stored notes in a dict keyed by id, with add, list, and delete functions.
- Learned type hints do not stop wrong types at runtime, Python only checks them with a tool.
- Learned list_notes should return notes instead of printing them, so the caller can decide what to do with them.
- Skipped the Pandas and Matplotlib part, the project does not use them.

## Day 3
- Learned sync code blocks: time.sleep(3) stops everything for 3 seconds.
- Learned async code does not block: await asyncio.sleep(1) lets other tasks run while waiting.
- Learned a coroutine is a function defined with async def, and await waits for it to finish.
- Learned asyncio.gather runs several coroutines together, and return_exceptions=True returns the error instead of stopping all tasks.
- Learned asyncio.run(main()) starts the event loop, and it must be under if __name__ == "__main__": so it does not run on import.