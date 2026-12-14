---
id: e-commerce-website
title: E-commerce Store
visibility: public
repository: https://github.com/simran-kalkeri/e-commerce-website
status: complete
---

# E-commerce Store

## Summary
The E-commerce Store is a full-stack online store with an admin back office, built by Simran on the MERN stack (MongoDB, Express, React, Node.js). Shoppers browse a storefront, filter products, pick variant options on a product detail page and manage a cart. Admins manage products, categories and variants, track stock, move orders through their status steps, and see sales on an analytics dashboard with order trends, top products and pincode-wise demand. Socket.IO pushes product changes to open browsers without a page reload.

## Why Simran built it
Simran built the E-commerce Store as an educational project that grew out of her earlier Inventory Management app. It started from the same code and was extended into a full e-commerce app (the backend calls this API version 2.0.0). The project shows a layered Node.js backend, variant-based product data, a cart and order flow, real-time updates with Socket.IO, and an admin analytics dashboard built on MongoDB aggregation pipelines.

## How it works
The E-commerce Store works like this:
1. A visitor registers and picks an account type: user (shopper) or admin. Login sets a JWT in an HttpOnly cookie.
2. A shopper browses the shop page, searches from the navbar, and filters by category, deals, new arrivals or best sellers.
3. On a product detail page the shopper picks variant options (for example RAM, size or colour), sees similar and recommended items, and adds the product to the cart. The server checks stock for every cart change.
4. Orders are placed through the orders API with a shipping address that must have a 6-digit Indian pincode. Each order keeps a status history: placed, shipped, delivered or cancelled. Cancelling an order puts the stock back.
5. Admins manage stock on the inventory page, create products with category specs and variants, and change order status.
6. The server sends Socket.IO events such as `product:created`, `product:updated`, `product:deleted`, `order:created` and `order:statusUpdated`, and the shop page updates without a reload.
7. Admins see charts on the analytics page: an order-status bar chart, order trends over time (30 days by default), top-selling products and a pincode-wise delivery table.

The E-commerce Store storefront also has a rotating hero banner, a Pinterest-style masonry grid, a wishlist and a light/dark theme toggle (both saved in the browser), and a settings page for profile, delivery addresses and security preferences. The cart API supports add, update quantity, remove and clear, plus a cart-count endpoint for the navbar badge.

## Architecture
The E-commerce Store has a React frontend and a Node.js/Express backend backed by MongoDB.
- Backend: requests flow through routes, then controllers (HTTP handling for auth, products, categories, orders and analytics), then services (business logic, database queries and analytics aggregations), then Mongoose models (User, Product with variants, Category with specs, Cart, Order, Purchase).
- `middleware/auth.js` provides `authenticate`, `optionalAuth`, `authorizeAdmin` and `authorizeUser`.
- A `socket/` module manages Socket.IO rooms and emit helpers. Clients join a room with their user ID and role.
- `server.js` sets up Express, the HTTP server and Socket.IO, and mounts the routes.
- Seed scripts (`scripts/seed.js` and `scripts/seedProducts.js`) load sample categories and variant products.
- Frontend: pages for Shop, Product Detail, Cart, Invoice, Inventory, Add Product, Analytics, Settings, Login and Register; components including a navigation bar, a dynamic header and a masonry product grid; chart components for order status, order trends and pincode stats; `AuthContext` and `ThemeContext`; and a `useSocket` hook.

## Key design decisions
- The E-commerce Store backend is layered as routes, controllers, services and models, so request handling, business logic and data access live in separate places.
- Stock is held per product variant, and each variant has its own spec map and price modifier. Categories define their spec options (select, colour or size), and each option can change the price.
- Shoppers see stock only as a status (In Stock, Low Stock below 10, Out of Stock), never the exact quantity; admins see the numbers.
- Authentication uses a JWT in an HttpOnly cookie with bcrypt password hashing, and role checks run both in server middleware and in protected React routes.
- Analytics are computed in the database with MongoDB aggregation pipelines and drawn with Recharts.
- Socket.IO events keep open browsers in sync with product and order changes without a page reload.

## Tech stack
- React 19, React Router 7 and Vite 7: the E-commerce Store frontend.
- Recharts 3: analytics charts.
- Socket.IO 4 (server and client): real-time product, order and cart events.
- React Icons and plain CSS with theme variables: styling, including a light/dark theme.
- Node.js and Express 4: the REST API.
- `jsonwebtoken`, `bcryptjs` and `cookie-parser`: authentication.
- MongoDB with Mongoose 8: data storage and aggregation pipelines for analytics.
- ESLint 9 and nodemon: development tooling.

## Links
- Repository: https://github.com/simran-kalkeri/e-commerce-website

## Frequently asked questions
**What is the E-commerce Store?**
A full-stack MERN online store by Simran with a shopper storefront, cart and orders, and an admin back office with inventory, variants and an analytics dashboard.

**How is it related to the Inventory Management project?**
The E-commerce Store started from the same code as Simran's Inventory Management app and grew into a full e-commerce app with a layered backend, variants, a cart, orders, Socket.IO and analytics.

**Does the E-commerce Store update in real time?**
Yes. Socket.IO events for product and order changes reach open browsers, and the shop page updates without a reload.

**What does the analytics dashboard show?**
Order counts by status, order trends over time, top-selling products and orders grouped by delivery pincode, computed with MongoDB aggregation pipelines and drawn with Recharts.

**How does login work in the E-commerce Store?**
A JWT is stored in an HttpOnly cookie, passwords are hashed with bcrypt, and admin and user roles are checked on the server and in the React routes.

**Can shoppers see exact stock numbers?**
No. Shoppers see In Stock, Low Stock (below 10) or Out of Stock; only admins see quantities.
