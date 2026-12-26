---
id: one-shelf
title: One Shelf
visibility: public
repository: https://github.com/simran-kalkeri/one-shelf
status: complete
---

# One Shelf

## Summary
One Shelf is an online store and its inventory system in one app, built by Simran with React, Node.js and MongoDB. Shoppers get a normal store: search, filters, a cart, checkout and orders. Staff get a dashboard for stock, orders and sales. Both use the same stock count, so the store can never sell what is not there. It also keeps a fair line for things that are sold out, survives a crash in the middle of an order, and advises staff when to order more. One Shelf was previously called the E-commerce Store.

## Why Simran built it
Simran built One Shelf as a rebuild of her earlier MERN e-commerce store, which had itself grown out of her Inventory Management app. The rebuild puts the shop and its stock room on one count, so what a shopper sees is what is really there.

## The problem
In many small online shops, the store and the stock room keep separate counts. When the counts drift apart, or when many people order the last few of something at the same moment, the shop sells things it does not have. A crash halfway through an order can also leave the count wrong, and people who wanted something that sold out are simply turned away.

## How it works
For shoppers, One Shelf has:
- Search, categories, filters by price and rating, deals, best sellers, new arrivals and a wishlist.
- Sizes, colours or any other options, each with its own price and stock.
- A cart, and a button to order one thing straight away. Checkout sets your things aside for ten minutes while you type your address.
- Orders you can follow and cancel, and an invoice you can print.
- Notify me on anything sold out: you join a line, and when it is back one is kept for you for 24 hours.
- Reviews, only from people who received the thing.
- Orders are paid on delivery; there is no online payment.

For staff, the dashboard shows:
- The count of everything, changing as people order.
- What to order, how many, and what will run out before a delivery can arrive, counting the people who are waiting for sold-out things.
- Orders to pack and send, returns and damaged goods.
- Deliveries, hand counts and the full history of every item.
- Sales by day, product and pincode, and a stock list for a spreadsheet.
- Adding and changing products.

## How it stays right
- The last one is sold once. Checkout sets aside the whole basket or none of it. When 200 people go for the last 10 at the same moment, exactly 10 get one. The tests check this on every run, and with MongoDB they also let two copies of the shop sell from one shelf.
- A crash loses nothing. The new count and the reason for it are saved in one write, then copied to a ledger, and every step can be repeated safely. A test stops the shop at each write in turn, starts it again, and checks that the ledger adds up to the shelf.
- The line is fair. Whoever asked first gets the next one, whether it comes from a delivery, a cancelled order or somebody who did not pay. If they do not order it within 24 hours, it goes to the next person.
- Shoppers never see the exact stock. They see "In stock", "Only 3 left" or "Sold out".
- Accounts are careful. Passwords are hashed with scrypt, the sign-in cookie cannot be read by scripts, nobody can sign up as staff, and changing a password signs out every other device.

## Results
One Shelf's benchmark (`npm run bench`) sells 400 invented products for a year. Each way of deciding when to order was tuned on 150 other products and given the same limits: about 21 days of stock on the shelf and at most 30 deliveries a year for each product.
- Order when fewer than 10 are left: 69.3% of people found what they wanted, 110 days with an empty shelf, 20 deliveries a year.
- Order when 18 days of it are left: 97.7% found what they wanted, 6.2 empty days, 21 deliveries a year.
- One Shelf's advice, which also looks at how unsteady the sales are: 98.8% found what they wanted, 2.4 empty days, 27 deliveries a year.
One Shelf calls more deliveries than the other two to get there. The sales are invented, with weekends, seasons, festivals, growth and lumpy demand. Put another way, out of 1,000 people who wanted something over a year, 307, 23 and 12 went home with nothing.

## Architecture
- `core/`: the rules for stock, orders and ordering advice, with no server and no database.
- `server/`: the shop, sign-in, storage, web routes and live updates over WebSockets. It keeps everything in MongoDB, or in one file when no database is set.
- `web/`: the React app with the store and the staff dashboard.
- `tests/`: 45 tests run with `npm test`.
- `bench/`: the ordering benchmark.
- `site/`: the project website, which runs the same `core/` and shop code in the browser.

## Key design decisions
- One stock count shared by the store and the stock room, instead of two counts kept in step.
- Whole baskets are set aside or refused together, so nobody pays for half an order.
- Every change of stock is written together with its reason and copied to a ledger, so a crash can be put right on the next start.
- Days when the shelf stood empty are not counted as days when nobody wanted the thing, so the ordering advice is not fooled by sell-outs.
- Shoppers see only "In stock", "Only 3 left" or "Sold out", never the exact count.

## Tech stack
- React 19 and Vite: the store and the dashboard.
- Node.js and Express: the server.
- MongoDB, or a single file: storage.
- WebSockets (ws): live updates of the count.
- JSON Web Tokens in a script-proof cookie, and scrypt: sign-in.
- Node's built-in test runner: the tests.
- GitHub Actions and GitHub Pages: tests and the project website.

## Links
- Website: https://simran-kalkeri.github.io/one-shelf/
- Repository: https://github.com/simran-kalkeri/one-shelf

## Frequently asked questions
**What is One Shelf?**
An online store and its inventory system in one app, so the store can never sell what is not there.

**Is One Shelf the same as Simran's E-commerce Store?**
Yes. One Shelf is the new name of the E-commerce Store, rebuilt so the shop and the stock room share one count.

**What happens when many people order the last item at once?**
Checkout sets aside the whole basket or none of it. When 200 people go for the last 10 at the same moment, exactly 10 get one, and the tests check this on every run.

**What happens if the shop crashes during an order?**
Nothing is lost. Each change of stock and its reason are saved in one write and copied to a ledger, and a test stops the shop at every write and checks that the ledger still adds up.

**What does Notify me do?**
On anything sold out, you join a line. When it is back, one is kept for you for 24 hours, then it goes to the next person.

**How good is the ordering advice?**
In a benchmark of 400 invented products over a year, 98.8% of people found what they wanted with One Shelf's advice, against 97.7% when ordering at 18 days of stock left and 69.3% when ordering at fewer than 10 left. It uses more deliveries to get there.

**Can I try One Shelf?**
Yes. The project website lets you shop from a shelf, send 200 people after 10 kites and pull the plug mid-order. To run the full app, clone the repository and run `npm install` and `npm run demo`, which opens with a month of made-up sales.

**Does One Shelf take online payments?**
No. Orders are paid on delivery.
