---
id: task-tracker
title: Task Tracker
visibility: public
repository: https://github.com/simran-kalkeri/task-tracker
status: complete
---

# Task Tracker

## Summary
Task Tracker is a small full-stack MERN app built by Simran. Users add tasks with a title and description, move each one through Open, In Progress and Done, and delete it when finished. It is a compact, end-to-end example of a React frontend talking to an Express and MongoDB REST API, with Docker images for both services and a GitHub Actions CI pipeline.

## Why Simran built it
Simran built Task Tracker as a compact, end-to-end example of the full MERN workflow: a React frontend, an Express and MongoDB REST API, Docker images for both services wired together with Docker Compose, and a GitHub Actions pipeline that builds everything on every push.

## How it works
Task Tracker works like this:
1. The user types a task title (required) and an optional description and clicks Add Task. The frontend sends a POST request to the `/tasks` API, and the list refreshes.
2. Each task card shows its status with Next Status and Delete buttons.
3. Next Status sends a PUT request that moves the task from Open to In Progress to Done, then back to Open.
4. Delete sends a DELETE request and removes the task.
5. The backend stores tasks in MongoDB through a Mongoose model with timestamps and a `status` field that only accepts Open, In Progress or Done.

## Architecture
Task Tracker has two services.
- Backend (`backend/src/`): `app.js` sets up the Express app, connects to MongoDB and mounts `/tasks`; `models/task.js` defines title, description and status; `routes/tasks.js` holds the create, read, update and delete routes.
- Frontend (`frontend/src/`): `App.js` lays out the page and refreshes the list after a task is added; `TaskForm.js` creates tasks; `TaskList.js` lists tasks, cycles their status and deletes them. Axios makes the API calls.
- `docker-compose.yml` runs the backend on port 5000 and the frontend on port 3000. The frontend image builds the React app and serves it with `serve`.
- `.github/workflows/ci.yml` runs on pushes and pull requests to `main`.

## Key design decisions
- Task Tracker's frontend reads its API address from `REACT_APP_API_URL`, so it can point at a local or a hosted backend.
- The task status is an enum checked by the Mongoose model, so only Open, In Progress or Done can be stored.
- Each service has its own Dockerfile, and Docker Compose wires them together so the whole app starts with one command.
- CI uses Node 20 and a MongoDB service container, installs both apps, runs the backend test step, builds the frontend and runs `docker compose build`.

## Tech stack
- React 19 (Create React App) and Axios: the Task Tracker frontend.
- Node.js 20 and Express 5: the REST API.
- MongoDB with Mongoose 8: task storage.
- Docker and Docker Compose: container images for the backend and frontend.
- GitHub Actions: CI on pushes and pull requests to `main`.
- Jest and Supertest: backend testing.
- nodemon: development server.

## Links
- Repository: https://github.com/simran-kalkeri/task-tracker

## Frequently asked questions
**What is Task Tracker?**
A small MERN app by Simran for adding tasks, moving them through Open, In Progress and Done, and deleting them.

**What API does Task Tracker have?**
A REST API on `/tasks` with create (POST), list (GET), get one (GET `/tasks/:id`), update (PUT `/tasks/:id`) and delete (DELETE `/tasks/:id`).

**Can Task Tracker run in Docker?**
Yes. There are Dockerfiles for the backend and the frontend, and `docker compose up --build` starts both, with the backend on port 5000 and the frontend on port 3000.

**Does Task Tracker have CI?**
Yes. A GitHub Actions workflow installs both apps, runs the backend test step, builds the frontend and builds the Docker images on every push or pull request to `main`.

**What statuses can a task have?**
Open, In Progress and Done. The Next Status button cycles through them and returns to Open after Done.
