---
id: inventory-management-system
title: Inventory Management
visibility: public
repository: https://github.com/simran-kalkeri/inventory-management-system
status: complete
---

# Inventory Management

## Summary
Inventory Management is a full-stack MERN inventory app built by Simran with two roles. Admins manage the product catalogue and stock levels. Users browse a shop, purchase products and see their purchase invoices. The app keeps stock in one place, updates it on every purchase and shows clear stock-status badges.

## Why Simran built it
Simran built Inventory Management as an educational project and the first version of what later became her E-commerce Store. It shows a complete MERN app with JWT authentication in HttpOnly cookies, role-based access for admins and users, and stock that is checked and updated on the server with every purchase.

## The problem
Inventory Management addresses how small shops often track stock in spreadsheets, where it is easy to oversell or miss low stock. The app keeps stock in one place, reduces it on every purchase after a server-side stock check, and shows a status badge so low stock is easy to spot.

## How it works
Inventory Management works like this:
1. A visitor registers and chooses an account type: admin (inventory management) or regular user. Passwords are hashed with bcrypt, and login sets a JWT in an HttpOnly cookie that lasts 30 days.
2. Each role is sent to its own pages by protected React routes, and the server checks the role with middleware.
3. An admin opens the Inventory page to view, edit, restock or delete products, and the Add Product page to create new ones. Each product has a name, category, price and quantity. The footer shows a live product count.
4. A user opens the Shop page, browses products by stock status and purchases a quantity. The server checks the stock, reduces it, and saves the purchase as a `Purchase` record. If the stock is too low, the purchase is refused with a message showing how many items are available.
5. The user opens the Invoices page to see past purchases with a grand total.

## Architecture
Inventory Management has a React frontend and a Node.js/Express backend backed by MongoDB.
- `backend/server.js`: the Express app, auth routes and MongoDB connection.
- `backend/routes/products.js`: product create, read, update and delete, purchase, and purchase-history routes.
- `backend/middleware/auth.js`: `authenticate`, `authorizeAdmin`, `authorizeUser` and token generation.
- Models: `Product` (name, category, price, quantity, plus a computed stock status), `Purchase` (user, line items, total amount, purchase date) and `User` (name, email, hashed password, role).
- Frontend: a router with protected routes, a role-aware navbar, product card, form and list components, an `AuthContext` for login state, and pages for Inventory, Add Product, Shop, Invoices, Login and Register.

## Key design decisions
- Inventory Management shows regular users only a stock status, never the exact quantity: In Stock (10 or more), Low Stock (fewer than 10) or Out of Stock (0).
- Stock is checked and reduced on the server, not in the browser, and each purchase is saved as its own `Purchase` record, which the Invoices page lists with a grand total.
- Validation runs on both client and server: all fields are required, and price and quantity cannot be negative, which is also enforced in the Mongoose schema.
- Authentication uses a JWT in an HttpOnly cookie, and role checks happen both in server middleware and in React routes.
- Errors share one shape, `{ success: false, message }`, with status 400, 401, 403, 404 or 500 as appropriate.

## Tech stack
- React 19, React Router 7 and Vite 7: the Inventory Management frontend.
- Plain CSS: a dark theme with gradient accents, hover animations and a responsive grid.
- Node.js and Express 4: the REST API.
- `jsonwebtoken`, `bcryptjs` and `cookie-parser`: authentication.
- MongoDB with Mongoose 8: products, purchases and users.
- ESLint 9 and nodemon: development tooling.

## Next steps
Inventory Management was followed by Simran's E-commerce Store, which grew from the same code and adds multi-item cart checkout, orders, categories with variants, analytics and Socket.IO live updates.

## Links
- Repository: https://github.com/simran-kalkeri/inventory-management-system

## Frequently asked questions
**What is Inventory Management?**
A full-stack MERN app by Simran where admins manage products and stock, and users purchase products and see their invoices.

**What roles does Inventory Management have?**
Two: admin, who adds, edits, restocks and deletes products, and user, who shops and sees purchase history.

**How does Inventory Management prevent overselling?**
The server checks stock before every purchase and reduces it in the same step. A purchase larger than the available stock is refused.

**What do the stock badges mean?**
In Stock means 10 or more, Low Stock means fewer than 10, and Out of Stock means 0. Regular users see only the badge, not the number.

**How is Inventory Management related to the E-commerce Store?**
Inventory Management is the first version. The E-commerce Store grew from the same code and adds a cart, orders, variants, analytics and real-time updates.
