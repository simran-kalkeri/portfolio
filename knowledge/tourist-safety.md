---
id: tourist-safety
title: Tourist Safety ID
visibility: public
repository: https://github.com/simran-kalkeri/tourist-safety
status: complete
---

# Tourist Safety ID

## Summary
Tourist Safety ID is a prototype digital ID for tourists built by Simran, issued as an ERC-721 token on an Ethereum chain. A tourist connects MetaMask and enters their Aadhaar or passport number, itinerary, emergency contact and how long the ID should last. An Express backend hashes the ID number, mints a `TouristID` NFT to the tourist's wallet with the trip data and an expiry, and stores a copy in MongoDB. Authorities can look up or verify an ID by token number, and tourists can raise SOS alerts.

## Why Simran built it
Simran built Tourist Safety ID to replace paper-based tourist identity checks, which are easy to forge, with a time-limited, tamper-evident ID on a blockchain. The project shows a Solidity smart contract, a backend that signs blockchain transactions, and a browser wallet flow working together.

## The problem
Tourist Safety ID addresses the fact that tourist identity checks are usually paper-based and easy to forge. A time-limited, on-chain ID that only the issuing authority can mint gives police and tourism staff a quick, tamper-evident way to confirm who a visitor is and whether their permit is still valid, without storing the raw Aadhaar or passport number.

## How it works
Tourist Safety ID works like this:
1. The tourist opens the registration page, clicks Connect Wallet and approves in MetaMask.
2. The tourist enters an Aadhaar or passport number, itinerary, emergency contact and validity in days, then clicks Register & Issue ID.
3. The Express backend hashes the Aadhaar or passport number with SHA-256 so the raw number never goes on-chain.
4. The backend signs an `issueID` transaction with the issuing authority's wallet. The contract mints a `TouristID` token to the tourist's wallet, storing the ID-number hash, itinerary, emergency contacts and a `validUntil` timestamp, and emits a `TouristIDIssued` event.
5. The backend reads the new token ID from that event, saves the tourist record to MongoDB, and the page shows the token ID. The page also writes the issued ID to a Firebase Firestore `tourists` collection.
6. Anyone with the token number can call `/verify/:tokenId` to check that the ID exists and has not expired, or `/tourist/:tokenId` for the combined on-chain data and MongoDB record.
7. Tourists can raise SOS alerts with a message and optional coordinates through `/sos`, and `/alerts` lists the latest alerts.
8. Once an ID has expired, `burnExpired` burns the token and deletes its data.

## Architecture
Tourist Safety ID has three parts.
- Smart contract (`contracts/TouristID.sol`): an ERC-721 token named `TouristID` (symbol `TID`) built on OpenZeppelin's `ERC721` and `Ownable`. Only the owner, the issuing authority, can call `issueID`. It also provides `getTouristData`, `tokenExists`, `isValid` and `burnExpired`.
- Backend (`server.js`): an Express 5 API that signs transactions with a server wallet through ethers v6 and stores records in MongoDB. Endpoints: a health check, `/register`, `/tourist/:tokenId`, `/verify/:tokenId`, `/sos` and `/alerts`.
- Registration page (`index.html`): a single-page React form loaded from CDNs with no build step, styled with Tailwind. It connects to MetaMask, has an English/Hindi language toggle and a dark/light theme, posts to `/register` and mirrors the issued ID to Firestore.
- Hardhat scripts: `scripts/deploy.js` deploys the contract with the first Hardhat account as owner and issues a sample ID; `scripts/interact.js` reads a token's owner, data and validity.

## Key design decisions
- Tourist Safety ID stores only a SHA-256 hash of the Aadhaar or passport number on-chain, so the raw number is never written to the blockchain.
- Only the contract owner, the issuing authority, can mint IDs, which keeps issuance under the authority's control.
- Each ID carries a `validUntil` timestamp, so validity is a simple on-chain check, and expired IDs can be burned with `burnExpired`.
- Records are kept both on-chain and in MongoDB, and the lookup endpoint returns both together.
- The registration page loads React, Tailwind and ethers from CDNs, so it runs as a single HTML file with no build step.

## Tech stack
- Solidity 0.8.20 and OpenZeppelin Contracts 5: the Tourist Safety ID ERC-721 contract.
- Hardhat 2 with hardhat-toolbox: compiling, deploying and running a local chain (chain ID 1337).
- Node.js, Express 5 and ethers 6: the backend API and transaction signing.
- crypto-js: SHA-256 hashing of the ID number.
- MongoDB with Mongoose 8: off-chain tourist records and SOS alerts.
- React 18 (UMD build with Babel standalone), Tailwind CSS and ethers 5: the registration page.
- MetaMask: the tourist's wallet connection.
- Firebase Firestore: a browser-side copy of issued IDs.

## Next steps
A future direction for Tourist Safety ID is geofenced safety zones, using the Turf.js geospatial library.

## Links
- Repository: https://github.com/simran-kalkeri/tourist-safety

## Frequently asked questions
**What is Tourist Safety ID?**
A prototype by Simran that issues tourists a time-limited digital ID as an ERC-721 token on an Ethereum chain, with lookup, verification and SOS alerts.

**Is the Aadhaar or passport number stored on the blockchain?**
No. Tourist Safety ID hashes it with SHA-256 and stores only the hash on-chain.

**Who can issue a Tourist Safety ID?**
Only the contract owner, the issuing authority. The backend signs the `issueID` transaction with that wallet.

**How is an ID verified?**
The `/verify/:tokenId` endpoint checks that the token exists and that its `validUntil` time has not passed.

**What happens when an ID expires?**
It stops counting as valid, and the `burnExpired` function can burn the token and delete its data.

**Which blockchain does Tourist Safety ID run on?**
It runs on a local Hardhat Ethereum node (chain ID 1337) during development, with the tourist connecting through MetaMask.
