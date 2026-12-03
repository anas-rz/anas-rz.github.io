---
layout: page
title: "Real-Time Food Delivery Platform"
description: "GraphQL backend with sub-second live order updates, a React 19 web client, and two React Native/Expo mobile apps for customers and managers."
importance: 1
category: "Full-Stack"
related_publications: false
---

<!-- prettier-ignore-start -->
> **At a glance:** Four connected apps (backend, web, customer mobile, manager mobile) that push new orders to the kitchen in **under a second**, with role-based security and English/Urdu support.
{: .block-tip }
<!-- prettier-ignore-end -->

**Stack:** Node.js, Express, Apollo Server 4, GraphQL, WebSockets (`graphql-ws`), MongoDB, React 19, Vite, Tailwind CSS v4, React Native, Expo SDK 53, TypeScript, Apollo Client, Cloudinary, JWT, RBAC

---

## What I built

- **Real-time backend (`restaurant-apollo-backend`):**
  - A standalone GraphQL service built on Apollo Server 4 and MongoDB.
  - WebSocket subscriptions (`graphql-ws`, Pub/Sub) that push new orders (`NEW_ORDER_ADDED`) to operations dashboards with **sub-second latency**.
  - Role-based access control across `ADMIN`, `MANAGER`, `STAFF`, and `CUSTOMER`, using JWT and bcrypt.
- **Customer mobile app (`UserFrontendRestaurantNative`):**
  - Built with **React Native**, **Expo Router**, and **TypeScript**.
  - A cart that persists between sessions, promotional banners, order history tracking, and English/Urdu localization.
- **Manager operations app (`RestaurantFrontendNative`):**
  - A live order queue (Pending → Preparing → Out for Delivery → Completed).
  - Menu management, with image uploads straight to the Cloudinary CDN through `apollo-upload-client`.
- **Web ordering client (`restaurant-app-web-frontend`):**
  - Built with **React 19**, **Vite**, and **Tailwind CSS v4**.
  - English/Urdu localization and validation of delivery and contact details.
