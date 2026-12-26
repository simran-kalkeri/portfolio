---
id: youth-competency-graph
title: Youth Competency Graph
visibility: public
repository: https://github.com/simran-kalkeri/Youth-Competency-Graph
status: complete
---

# Youth Competency Graph

## Summary
Youth Competency Graph (Youth Competency Intelligence Graph) is a MERN career development platform that aims to bridge the gap between education and employability. It models skill dependencies as a directed acyclic graph (DAG) and uses it to give each user a personalised learning path, a readiness percentage for their target role and resource recommendations based on their skill gaps. It also includes a psychometric test suite for cognitive aptitude.

## Why Simran built it
Youth Competency Graph was built as a team project by Rishi P Kulkarni (geeky-rish, who created it), Simran Kalkeri, Amaanali Doddamani and Sparsh S Naik.
Youth Competency Graph shows how a graph of skill dependencies can turn "what should I learn next?" into a concrete, ordered learning path towards a target role, instead of a flat checklist of skills.

## The problem
Youth Competency Graph addresses the gap between what students learn and what roles need. A plain list of skills does not show which skills depend on others or how close someone is to being ready for a role. Mapping skills to target roles as a dependency graph makes both visible.

## How it works
Youth Competency Graph works like this:
- Intelligent skill mapping: skill dependencies are stored as a directed graph (DAG), and a topological sort produces the order of the learning path.
- Role readiness tracker: the platform shows a live percentage of readiness for the user's target role based on the skills they have acquired.
- Interactive dashboard: analytics showing aptitude scores, skill progress and career insights, with the skill graph drawn as an interactive diagram.
- Psychometric assessment: a cognitive test module (numerical, verbal, abstract and more) with immediate graphical feedback.
- Smart recommendations: algorithmic suggestions for learning resources based on each user's skill gaps.

Youth Competency Graph uses small, readable rules rather than a black box:
- Role readiness = mastered required skills ÷ required skills × 100. Optional skills do not change the score.
- Next-best skill priority = 10 × the number of target roles that need it − 2 × its difficulty, plus 20 if its prerequisites are already mastered. So skills you are ready to learn jump the queue and harder skills sink a little.
- Resources for a missing skill are ranked by 10 × the skills they cover, plus bonuses when the difficulty fits and for docs or courses, minus 10 when an advanced resource is offered to a beginner.
- The psychometric suite has a 40-question bank across six sections: numerical, verbal, logical and abstract reasoning, situational judgement, and spatial or mechanical reasoning.
- Authentication: sign-up and login with JWT, bcrypt password hashing and email OTP verification.

## Architecture
Youth Competency Graph has two parts:
- `client/`: a React app built with Vite, with pages for the dashboard, skills and learning path, Redux slices for authentication and data, and an API service layer.
- `server/`: a Node.js and Express API with controllers for authentication, skills and recommendations, Mongoose models for users, skills, OTPs and roles, and helpers for sending email, generating OTPs and running the graph algorithms. A seed script loads starter data.

## Tech stack
Youth Competency Graph uses React with Vite, Redux Toolkit, Tailwind CSS, React Flow and Dagre.js for auto-laid-out graphs, Lucide icons and Axios on the frontend, and Node.js, Express, MongoDB with Mongoose, JWT, NodeMailer for OTP email, bcrypt.js and CORS on the backend.

## Links
- Website: https://sparshsunilnaik.github.io/Youth-Competency-Graph/ (made by teammate Sparsh S Naik; you can explore the graph, see the rules work live and try a six-question aptitude sample, all in the browser)
- Repository: https://github.com/simran-kalkeri/Youth-Competency-Graph
- Team's original repository: https://github.com/geeky-rish/Youth-Competency-Graph

## Frequently asked questions
**How does Youth Competency Graph decide the learning path?**
It stores skill dependencies as a directed acyclic graph and topologically sorts it, so prerequisite skills always come before the skills that depend on them. Separately, the dashboard's Next best skill list ranks missing skills by priority: 10 × the number of target roles that need the skill − 2 × its difficulty, plus 20 if its prerequisites are already mastered.

**What is the role readiness tracker?**
A live percentage showing how ready a user is for their target role, based on the skills they have acquired.

**How is the skill graph shown?**
As an interactive diagram drawn with React Flow and laid out automatically with Dagre.js.

**Does Youth Competency Graph have a website or demo?**
Yes. Teammate Sparsh S Naik made a project website at https://sparshsunilnaik.github.io/Youth-Competency-Graph/ where you can explore the competency graph, watch the priority rules recalculate and try a six-question aptitude sample. It runs in the browser, with no sign-in.

**Who built Youth Competency Graph?**
A team of four: Rishi P Kulkarni, who created the project, Simran Kalkeri, Amaanali Doddamani and Sparsh S Naik.
