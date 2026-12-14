---
id: verdantia
title: Verdantia
visibility: public
repository: https://github.com/simran-kalkeri/verdantia
status: complete
---

# Verdantia

## Summary
Verdantia is a static website for Simran's Design and Analysis of Algorithms (DAA) course project at KLE Technological University. The project plans a fictional smart city, Verdantia, near the Malaprabha river, designs its railway network, and uses classic algorithms and data structures to solve the network's problems: supply-chain routing, fare calculation, security, route planning, train scheduling and a lost-and-found system. The site presents the city blueprint, the business cases, a budget, links to the UN Sustainable Development Goals, a complexity analysis and reflections.

## Why Simran built it
Simran built Verdantia for her Design and Analysis of Algorithms course at KLE Technological University. The course objectives it covers are algorithm analysis, optimised problem solving and practical application: the project takes classic algorithms and applies them to the planning problems of a city railway network.

## The problem
Verdantia frames its course problem around the railway network of a planned city. The project site sets out a problem statement and the causes of the railway problems, then works through six business cases: an improved supply chain network, fare calculation for passengers, enhancement of security, route planning, scheduling of trains, and a lost and found department. The cases were chosen with the Analytic Hierarchy Process (AHP), scoring each idea on impact, feasibility, cost-effectiveness and innovation.

## How it works
The Verdantia website has eight pages that share a navigation bar:
1. Home: the course objectives and course details.
2. Course Project: the problem statement, causes of the railway problems, the AHP evaluation method, the selected cases, brainstormed ideas and reference links.
3. Business Case Studies: the six business cases and the algorithm planned for each.
4. SDG: links to SDG 9 (Industry, Innovation and Infrastructure), SDG 11 (Sustainable Cities) and SDG 13 (Climate Action).
5. Budget: a city overview, jobs, population, revenue model, sustainability measures and the sector budget.
6. Technical Aspects: the time and space complexity of each algorithm, plus scalability and performance notes.
7. Blueprint (linked from Home): the city plan and railway network maps, and a 27 × 27 station distance matrix in kilometres, taken from a hand-drawn railway network with numbered stations and the distances between them.
8. Reflections: theory and course-project reflections and future improvements.

Verdantia's Technical Aspects page gives the complexity of each algorithm used:
- Dijkstra's: O(V²) time with an adjacency matrix, O((V+E) log V) with a min-heap; O(V+E) space.
- Hash tables: O(1) average and O(n) worst-case time; O(n) space.
- Kruskal's: O(E log V) time; O(E+V) space.
- Prim's: O((V+E) log V) time; O(V+E) space.
- Sorting: O(n log n) time; O(n) space for merge sort and O(log n) for quick sort.
- Brute-force string search: O(nm) time; O(1) space.

Verdantia's Budget page proposes a city budget of ₹78,300 crore a year, rising 2% each year, for an initial population of about 20 lakh. The largest items are residential (₹25,000 crore), education, sports, arts and culture (₹21,000 crore), health (₹10,000 crore) and public transport (₹7,000 crore).

## Architecture
Verdantia is a static site with no backend or database. Each page is one HTML file with its own CSS file (for example `index.html` with `index.css`, `blueprint.html` with `blueprint.css`). A small vanilla JavaScript snippet toggles the mobile navigation menu. A GitHub Actions workflow (`.github/workflows/static.yml`) uploads the repository as a GitHub Pages artifact and deploys it on every push to `main`, and it can also be run by hand.

## Key design decisions
- Verdantia matches each railway business case to an algorithm or data structure:
  - Improved supply chain network: Dijkstra's algorithm.
  - Fare calculation for passengers: Dijkstra's algorithm.
  - Enhancement of security: hash tables.
  - Route planning: Prim's algorithm, with Kruskal's also analysed.
  - Scheduling of trains: sorting.
  - Lost and found department: brute-force string search and a file management system.
- The business cases were selected with the Analytic Hierarchy Process, scoring ideas on impact, feasibility, cost-effectiveness and innovation.
- The site is plain HTML, CSS and JavaScript with no build step, deployed automatically to GitHub Pages.

## Tech stack
- HTML5 and CSS3: the Verdantia pages, with one stylesheet per page.
- Vanilla JavaScript: the mobile navigation toggle.
- Typed.js: typing animation.
- Font Awesome, Feather Icons and Google Fonts (Poppins): icons and typography.
- GitHub Actions and GitHub Pages: automatic deployment.

## Next steps
Verdantia's own future-work notes point to further algorithm optimisation, machine learning for predictive modelling, and advanced data structures for faster data processing.

## Links
- Repository: https://github.com/simran-kalkeri/verdantia

## Frequently asked questions
**What is Verdantia?**
A static website for Simran's Design and Analysis of Algorithms course project at KLE Technological University, about planning the railway network of a fictional smart city near the Malaprabha river.

**Which algorithms does Verdantia use?**
Dijkstra's for supply-chain routing and fare calculation, hash tables for security, Prim's (with Kruskal's also analysed) for route planning, sorting for train scheduling, and brute-force string search for lost and found.

**How were Verdantia's business cases chosen?**
With the Analytic Hierarchy Process, scoring each idea on impact, feasibility, cost-effectiveness and innovation.

**Which Sustainable Development Goals does Verdantia link to?**
SDG 9 (Industry, Innovation and Infrastructure), SDG 11 (Sustainable Cities) and SDG 13 (Climate Action).

**How big is Verdantia's railway network?**
The blueprint has 27 stations, with a 27 × 27 distance matrix in kilometres.

**How is Verdantia deployed?**
As a static site on GitHub Pages, deployed by a GitHub Actions workflow on every push to `main`.
