---
id: kairos
title: Kairos
visibility: public
repository: https://github.com/simran-kalkeri/kairos
live: https://simran-kalkeri.github.io/kairos/app/
status: complete
---

# Kairos

## Summary
Kairos is a planner, built by Simran, that learns how long your work really takes. You give it tasks with your own time estimates, deadlines and dependencies, plus the hours you are free each week. It times your work, learns how far off your estimates usually are for each kind of task, plans the corrected work into your free time, and shows which deadlines are at risk. It is a MERN app that uses no LLM: every number comes from statistics and scheduling formulas that can be checked. A live demo runs the whole app in the browser on a sample student's week.

## Why Simran built it
Kairos started as Simran's basic MERN task tracker, called Task Tracker, and was rebuilt as Kairos in December 2026. The rebuild turned a simple to-do list into a planner that answers a harder question: given how long your work really takes, will it fit into your free time before the deadlines?

## The problem
Kairos addresses the gap between how long people think work will take and how long it does take. A plan made from raw estimates can look safe while a deadline is already at risk. In the Kairos sample week, a student's open work adds up to 8 h 10 min at their own estimates and finishes on Friday evening. At the pace learned from their 28 finished tasks, the same work is 10 h 14 min and runs until Saturday.

## How it works
Kairos works like this:
1. The user adds tasks with a category (such as assignment, reading, coding or lab), an estimate, an optional deadline and any tasks it depends on, and sets their weekly free-time windows.
2. A built-in timer records the time spent, or time is logged by hand. Tasks move through Open, In Progress and Done, and a task can't be started or finished while something it depends on is unfinished.
3. Kairos learns a correction factor for each category from finished tasks. In the sample data, assignments take 1.43 times the estimate, coding 1.25 times and reading 1.20 times.
4. It plans the corrected work into the free-time windows in the user's timezone, with prerequisites first and the most urgent deadlines next, and draws the plan as a weekly timetable.
5. It simulates 2,000 possible weeks and reports, for each task with a deadline, the chance of missing it and the time by which it is done in 9 runs out of 10.
6. The user can commit to a plan, and Kairos later lists every task that now finishes later than committed, and by how much.

## Architecture
Kairos has a planning engine, an API and a web app.
- Engine (`backend/src/engine/`): plain JavaScript with no database or framework code. It covers estimation, free-time windows and timezones, the dependency graph, scheduling and deadline risk.
- Backend: an Express 5 API with Mongoose models for tasks, work sessions, settings and plan snapshots, and routes for tasks, the timer, the plan, insights and settings.
- Frontend: React 19 with Vite, with Plan, Tasks, Insights and Settings views, light and dark themes and hand-built SVG charts.
- Demo mode: the same frontend, with the API calls answered in the browser by the same planning engine. Data stays in the browser's local storage.
- GitHub Actions runs the tests, checks that the evaluation results reproduce, builds the Docker images, and publishes the project site and demo.

## Key design decisions
- Kairos uses statistics and scheduling algorithms instead of an LLM, so every number can be traced to a formula and tested.
- Estimation bias is learned per category from the log of actual over estimated time. Each category is pulled towards the user's overall pace, so one odd task can't swing the multiplier and a new category starts from the overall pace.
- Planning starts from earliest-deadline-first with modified deadlines: a task must finish early enough for the tasks waiting on it to finish too. A local search then moves single tasks and keeps only strict improvements, so the result is never worse than the starting order.
- Deadline risk comes from a Monte Carlo simulation with a seeded random generator, so the same tasks always give the same numbers.
- The engine is separate from the database and the framework, which is what lets the demo run the real planner in the browser.

## Results and evaluation
Kairos's scheduler is checked against brute force on random instances of 2 to 6 tasks. On maximum lateness with no minimum block length it matched the best possible order on all 500 instances. On the full comparison, earliest-deadline-first with local search matched the best order in 99.7% of instances, against 91.9% for earliest-deadline-first alone (91.3% with a 25-minute minimum block).

Kairos's estimates and risk forecasts were measured on simulated users, not real people: 300 users with 60 tasks each, with biases that differ by category and drift over time. Over 18,000 predictions, 42.2% of Kairos's corrected estimates were within 25% of the actual time, against 30.6% for raw estimates, and the median error fell from a factor of 1.49 to 1.31. Over 4,800 deadline forecasts, Kairos had a Brier score of 0.140, against 0.419 for a plain plan from raw estimates (lower is better).

Kairos has 37 engine tests, 22 API tests and 20 frontend tests.

## Tech stack
- React 19 and Vite: the Kairos frontend, with plain CSS and hand-built SVG charts.
- Node.js 24 and Express 5: the API.
- MongoDB with Mongoose 8: tasks, work sessions, settings and plan snapshots.
- Plain JavaScript with no dependencies: the planning engine.
- Vitest, Supertest, `mongodb-memory-server` and Testing Library: tests.
- Docker, Docker Compose and GitHub Actions: containers, CI and publishing the demo.

## Next steps
Next steps for Kairos, from its README roadmap, are collecting real usage data and reporting the same metrics on it, optional accounts, calendar import to subtract meetings and classes from free time, and giving recent tasks more weight so the model adapts faster.

## Links
- Repository: https://github.com/simran-kalkeri/kairos
- Project site: https://simran-kalkeri.github.io/kairos/
- Live demo: https://simran-kalkeri.github.io/kairos/app/

## Frequently asked questions
**What is Kairos?**
A planner by Simran that learns how long your work really takes, fits it into your free time and flags deadlines at risk.

**What happened to Task Tracker?**
Task Tracker was rebuilt and renamed Kairos in December 2026. The first version was a basic MERN task tracker.

**Does Kairos use AI?**
Kairos uses no LLM. It learns from the user's own history with statistics and plans with scheduling algorithms.

**Can I try Kairos?**
Yes. The live demo at https://simran-kalkeri.github.io/kairos/app/ runs the whole app in the browser on a sample week, and nothing typed there leaves the device.

**How does Kairos know a deadline is at risk?**
It simulates the planned work 2,000 times using the user's own variability and reports the share of runs in which the task finishes late.
