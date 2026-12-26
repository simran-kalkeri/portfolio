---
id: verdantia
title: Verdantia
visibility: public
repository: https://github.com/simran-kalkeri/verdantia
status: complete
---

# Verdantia

## Summary
Verdantia is the website of a four-person Design and Analysis of Algorithms (DAA) course project at KLE Technological University, which Simran was part of. The project plans a fictional smart city, Verdantia, near the Malaprabha river, designs its railway network, and uses classic algorithms and data structures to solve the network's problems: supply-chain routing, fare calculation, security, route planning, train scheduling and a lost-and-found system. The home page is a playable 3D model of the city that grows out of the team's hand-drawn plan. The other pages present the city blueprint, the business cases, a budget, links to the UN Sustainable Development Goals, a complexity analysis and reflections.

## Why Simran built it
Simran worked on Verdantia with Rishi P Kulkarni, Amaanali Doddamani and Sparsh S Naik for their Design and Analysis of Algorithms course at KLE Technological University. The course objectives it covers are algorithm analysis, optimised problem solving and practical application: the project takes classic algorithms and applies them to the planning problems of a city railway network.

## The problem
Verdantia frames its course problem around the railway network of a planned city. The project site sets out a problem statement and the causes of the railway problems, then works through six business cases: an improved supply chain network, fare calculation for passengers, enhancement of security, route planning, scheduling of trains, and a lost and found department. The cases were chosen with the Analytic Hierarchy Process (AHP), scoring each idea on impact, feasibility, cost-effectiveness and innovation.

## How it works
Verdantia's home page lets you try the ideas:
- The city: tap any of the 27 stations and the train finds the shortest way there with Dijkstra's algorithm.
- Lay the track: Prim's algorithm starts at station 1 and keeps adding the shortest link to somewhere new, choosing among 351 possible pairs of stations. It gives back the network the team drew: 26 links and 69 km.
- Departures: sort a board by time or by distance. The times are samples.
- Lockers: a name is hashed to a number that picks one of 12 lockers, so the same name always opens the same locker.
- Lost and found: a brute-force search slides a word along the text and checks every place it could fit.
- Budget: the city budget drawn as a skyline, where each window is ₹100 crore.

The Verdantia website has eight pages; the original course pages are linked from the home page's footer:
1. Home: the city model, the railway cases as things to try, and the budget.
2. Course Project: the problem statement, causes of the railway problems, the AHP evaluation method, the selected cases, brainstormed ideas and reference links.
3. Business Case Studies: the six business cases and the algorithm planned for each.
4. SDG: links to SDG 9 (Industry, Innovation and Infrastructure), SDG 11 (Sustainable Cities) and SDG 13 (Climate Action).
5. Budget: a city overview, jobs, population, revenue model, sustainability measures and the sector budget.
6. Technical Aspects: the time and space complexity of each algorithm, plus scalability and performance notes.
7. Blueprint: the city plan and railway network maps, and a 27 × 27 station distance matrix in kilometres, taken from a hand-drawn railway network with numbered stations and the distances between them.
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
Verdantia is a static site with no backend or database. The home page keeps its code in `assets/`: `plan.js` holds the station positions, distances, Dijkstra and Prim, `city.js` draws the 3D city with Three.js, and `app.js` runs the rest. Each course page is one HTML file, most with their own CSS file (for example `blueprint.html` with `blueprint.css`). A GitHub Actions workflow (`.github/workflows/static.yml`) uploads the repository as a GitHub Pages artifact and deploys it on every push to `main`, and it can also be run by hand.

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
- HTML5 and CSS3: the Verdantia pages.
- Vanilla JavaScript: the algorithms and everything you can try on the home page.
- Three.js: the 3D city on the home page.
- Typed.js: typing animation.
- Font Awesome, Feather Icons and Google Fonts (Poppins): icons and typography.
- GitHub Actions and GitHub Pages: automatic deployment.

## Next steps
Verdantia's own future-work notes point to further algorithm optimisation, machine learning for predictive modelling, and advanced data structures for faster data processing.

## Links
- Website: https://simran-kalkeri.github.io/verdantia/
- Repository: https://github.com/simran-kalkeri/verdantia
- Team site: https://geeky-rish.github.io/proj-verdantia.github.io/

## Frequently asked questions
**What is Verdantia?**
A website for a four-person Design and Analysis of Algorithms course project at KLE Technological University, about planning the railway network of a fictional smart city near the Malaprabha river.

**Which algorithms does Verdantia use?**
Dijkstra's for supply-chain routing and fare calculation, hash tables for security, Prim's (with Kruskal's also analysed) for route planning, sorting for train scheduling, and brute-force string search for lost and found.

**How were Verdantia's business cases chosen?**
With the Analytic Hierarchy Process, scoring each idea on impact, feasibility, cost-effectiveness and innovation.

**Which Sustainable Development Goals does Verdantia link to?**
SDG 9 (Industry, Innovation and Infrastructure), SDG 11 (Sustainable Cities) and SDG 13 (Climate Action).

**How big is Verdantia's railway network?**
It has 27 stations joined by 26 links and 69 km of track, with a 27 × 27 distance matrix in kilometres.

**Was Verdantia a team project?**
Yes, a team of four: Simran Kalkeri, Rishi P Kulkarni, Amaanali Doddamani and Sparsh S Naik.

**What can I try on the Verdantia website?**
Tap a station to see the shortest route, lay the metro with Prim's algorithm, sort a departure board, find the locker for a name, search the lost and found, and explore the budget as a skyline.

**Is Verdantia a real city?**
No, it is a made-up city that the team planned for their course.

**How is Verdantia deployed?**
As a static site on GitHub Pages, deployed by a GitHub Actions workflow on every push to `main`.
