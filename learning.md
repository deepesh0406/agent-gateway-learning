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
- Experiment: in async_demo.py, 3 users sleep for 1 second each (user 2 raises before sleeping).
  - With await asyncio.sleep(1): measured Took 1.0s. All three start at 0.0s and finish at 1.0s.
  - With time.sleep(1): measured Took 3.0s. Each user starts only after the previous one finishes.
  - Reason: time.sleep blocks the whole event loop, so gather cannot switch to another task. Never call blocking functions inside async def.

## Day 4
- Learned HTTP is stateless: the server does not remember earlier requests, so every request must carry its own credentials (for example an Authorization header with a token).
- Learned 401 Unauthorized means "I do not know who you are": the credentials are missing, invalid, or expired. Fix it by logging in again.
- Learned 403 Forbidden means "I know who you are, but you are not allowed": the user is authenticated but lacks permission. Logging in again does not help.
- Short version: 401 is an authentication problem, 403 is an authorization problem.


## Day 5
- Learned about fastapi which decides which function runs for which request as it connects the plain python code with the http status codes.
- A 422 means the input is invalid, like a missing field or wrong data type, so FastAPI stops the request before my function runs.
- The decorator, like @app.get("/notes"), tells FastAPI to call this function when a request comes to that route.
- My notes disappear on restart because they are stored only in memory, in a Python dict, and not in a database.

## Day 6
- Learned the difference between a Docker container and an image. So, docker image is the executable application artifact while docker container is the ruuning copy made from that image and actally starts the application.
- Volume is a storage kept outside the container so that the data can't be lost. So, if we delete the container then also we have our data saved as data is saved in pgdata volume
- API needs to use db because API would look for postgres inside its own container and it isn't there. Each container has it's own localhost and compose turns that name into right address.
- so while connecting the port on laptop to the one on container i found that port 8000 was being already used by some other container so i switched from port 8000 to port 8001 to connect with the container.

## Day 7
- Replaced the in-memory dictionary with a Postgres table using SQLAlchemy, so my notes survive a restart.
- The engine connects to the database using DATABASE_URL, the model (class Note) describes the table, and a session is one short conversation with the database.
- commit makes the changes permanent. Without it, the change is undone when the session closes. Reading does not need a commit.
- Bug I fixed: my password had an @ in it, which broke the database URL, so the API looked for a host called "xxx@db". I changed the password to only letters and numbers.
- The API crashed if it started before Postgres was ready. I added a healthcheck to db and depends_on to api, so the API waits.
- Tested it with docker compose down and then up: my notes were still there because they are stored in the pgdata volume, not in the container.