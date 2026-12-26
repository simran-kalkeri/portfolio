---
id: tourist-guardian
title: TouristGuardian
visibility: public
repository: https://github.com/simran-kalkeri/tourist-guardian
status: complete
---

# TouristGuardian

## Summary
TouristGuardian looks out for people travelling in remote places. It follows a trip against its plan, notices when something goes wrong, and gets the right people looking. It has a phone app with an SOS button, a live control room, a trained detector and a blockchain registry that shows if a report was changed. A team first built it for Smart India Hackathon 2025, where the team qualified, and Simran rebuilt it in December 2026.

## Why Simran built it
TouristGuardian was built by Simran's team for Smart India Hackathon 2025, under a tourism theme in which using blockchain was a requirement. The team focused on tourist safety in remote or unfamiliar areas, where authorities often lack a verified identity, a last known location and a quick way to raise and track an incident. They wanted the project to show identity, live location, geofenced risk zones, SOS handling and incident reports working together in one system, with the blockchain keeping identity and SOS records tamper-evident.

## The problem
TouristGuardian addresses safety in remote areas, and is set in North-East India. A traveller can get lost, be hurt, be taken away or go quiet, and it can take a long time before anyone notices. When they do, the authorities may not know who the person is or where they were last seen.

## How it works
TouristGuardian handles a trip in these steps:
1. The traveller starts a trip in the phone app with a name, an ID number, an emergency contact, dates and the places they plan to visit.
2. The phone shares its position once a minute. Without signal it keeps everything and sends it later, with any SOS first.
3. Walking into a risk zone warns the traveller and, for moderate and high risk zones, the control room.
4. Every minute a detector compares the trip with its plan: how long since the last signal, how far off the route, whether the person is moving away, and whether they are standing still where nobody stops. An alarm comes with its reason in words.
5. The big SOS button puts the person at the top of the control room with their last position and nearest police station. Only staff can close an SOS.
6. Staff close alerts with a note and write incident reports. Each registration, SOS and report leaves a fingerprint on a blockchain.
7. When the trip ends, the track, the last position and the emergency contact are deleted.

## Architecture
TouristGuardian has these parts:
- `app/`: the phone app, built with Expo and React Native for Android, iOS and the web, in eight languages.
- `web/`: the control room, built with React and Leaflet, with a live map, alerts, drawn risk zones and reports.
- `server/`: a Node.js and Express API with a WebSocket live feed. Records go to MongoDB, or to a file when no database is set.
- `core/`: distances, places, the trip simulator and the detector, shared by the server, the app and the project site.
- `contracts/`: the Solidity `TouristRegistry` contract on an Ethereum chain, reached with ethers.
- `ml/`: Python code that trains the LightGBM detector, and a benchmark.

## Key design decisions
- TouristGuardian keeps no passport or Aadhaar numbers. It stores a salted fingerprint, enough to check a number somebody shows.
- No names, numbers or positions go on the blockchain, only fingerprints and dates.
- Only police and admins can see an emergency contact, and every look is logged.
- The trained model is a small set of trees that runs inside the Node.js server, so no separate Python service is needed.
- The detector learned from trips in one set of places and is tested in places it had never seen.
- If the blockchain is unreachable, stamps wait and arrive once it is back.
- A face check at registration is optional and needs an outside service. Without one, people show as "not checked".

## Results and evaluation
TouristGuardian's detector was tested on 1,200 simulated trips in places it had never seen, half of them with something going wrong.
- It noticed 561 of 600 people in trouble, compared with 470 for fixed limits.
- The typical time to notice was 24 minutes, compared with 55.
- It raised 24 false alarms on 600 calm trips, compared with 388.
- Fixed limits were quicker for a vehicle that speeds away: 7 minutes against 17. Somebody hurt was the hardest case, with 111 of 150 noticed.
These are simulated trips, not real travellers. The team qualified in the Smart India Hackathon 2025.

## Tech stack
- TouristGuardian's control room uses React, Vite and Leaflet.
- Phone app: React Native with Expo.
- Server: Node.js, Express, WebSockets, and MongoDB or a file.
- Blockchain: Solidity, Hardhat and ethers.
- Detector: LightGBM, trained in Python and run in JavaScript.
- Places nearby come from OpenStreetMap.

## Challenges
The hardest part of building TouristGuardian was keeping MongoDB and the blockchain in sync under a high volume of location updates and SOS events. The hackathon version solved it by re-registering tourists missing on chain and adding a wallet pool and a transaction queue with retries. The rebuilt version keeps positions off the chain, and stamps that cannot be sent wait and arrive once when the chain is back.

## Next steps
TouristGuardian has only been measured on simulated trips, so the natural next step is trying it with real travellers. The five risk zones that come with it are examples and need replacing with official ones before anyone relies on them.

## Links
- Repository: https://github.com/simran-kalkeri/tourist-guardian
- Project site: https://simran-kalkeri.github.io/tourist-guardian/

## Frequently asked questions
**What is TouristGuardian?**
A safety system for people travelling in remote places: a phone app with an SOS button, a live control room, a detector that notices when a trip goes wrong, and tamper-evident records.

**Why use a blockchain?**
To show whether an SOS or a report was changed later. Each one leaves a fingerprint on an Ethereum contract, and an edited report stops matching. The hackathon theme also required blockchain.

**Is the location tracking real?**
The phone app shares the phone's real position once a minute. The demo and the benchmark simulate tourist movement with made-up travellers.

**How can a tourist raise an SOS?**
With the big SOS button in the phone app. Without signal the SOS is kept, even if the app closes, and is sent first when the signal returns.

**What does the ML part do?**
A LightGBM model of 120 small trees watches how each trip compares with its plan. In simulated tests it noticed 561 of 600 people in trouble, with 24 false alarms on 600 calm trips.

**How good or accurate is the TouristGuardian detector?**
On 1,200 simulated trips it noticed 561 of 600 people in trouble, typically within 24 minutes, and raised 24 false alarms on 600 calm trips. Fixed limits noticed 470, typically within 55 minutes, with 388 false alarms.

**What happens to people's data?**
ID numbers are never stored, and the track, last position and emergency contact are deleted when the trip ends.

**Is it deployed?**
The project site is live at https://simran-kalkeri.github.io/tourist-guardian/. The full system runs on your own computer with one demo command.

**Was it built alone?**
The first version was a team project for Smart India Hackathon 2025. Simran rebuilt it in December 2026.

**What changed in the rebuild?**
The detector is now trained and tested against fixed limits, the app works without signal, personal data is kept to a minimum, and the server is tested against a real private blockchain. The voice SOS and the separate Python service from the hackathon version were removed.
