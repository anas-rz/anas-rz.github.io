---
layout: page
title: "Pharmacy Point of Sale on AWS"
description: "Point-of-sale and inventory backend for a medical store: AWS S3 streaming uploads, MongoDB sales analytics, customer credit ledgers, and 5 user roles."
importance: 2
category: "Full-Stack"
related_publications: false
---

<!-- prettier-ignore-start -->
> **At a glance:** Runs a medical store's daily operations: sales, invoicing, stock, customer credit, and revenue reporting, with images on AWS S3 and five levels of access control.
{: .block-tip }
<!-- prettier-ignore-end -->

**Stack:** Node.js, Express, Apollo Server Express, GraphQL, MongoDB, Mongoose, AWS SDK v3 (S3 streaming), Cloudinary, JWT, RBAC

---

## What I built

- **Image storage on AWS S3:** a streaming upload pipeline using AWS SDK v3 (`@aws-sdk/client-s3`, `@aws-sdk/lib-storage`) for product and prescription images, with UUID-based keys.
- **Sales analytics:** MongoDB aggregation pipelines (`$match`, `$group`, `$sort`, `$dateToString`, `$sum`) for daily and weekly sales trends, revenue analytics, and profit margins by category.
- **Point of sale and invoicing:** sales resolvers and data models (`sale`, `saleItem`) that track line items, look up products by barcode or SKU, deduct stock automatically, apply discounts, and generate receipts.
- **Customer credit:** balance tracking and full ledger history for regular customers.
- **Five access roles:** `ADMIN`, `PHARMACIST`, `STAFF`, `MANAGER`, and `CUSTOMER`.
