---
layout: page
title: "Multi-Vendor Shopping Mall App (Flutter)"
description: "Cross-platform Flutter app with three roles (mall owner, shop owner, shopper), reactive state management, and English/Urdu localization."
importance: 3
category: "Full-Stack"
related_publications: false
---

<!-- prettier-ignore-start -->
> **At a glance:** One mobile app serving three kinds of users (the mall, its shops, and their customers), each with their own workflows, in two languages.
{: .block-tip }
<!-- prettier-ignore-end -->

**Stack:** Flutter SDK, Dart, Provider (state management), ARB localization (`intl`), Image Picker

---

## What I built

- **Three-role architecture:**
  - **Mall Owner:** runs the mall and approves shops.
  - **Shop Owner:** manages inventory and creates, edits, and deletes products, with camera image capture.
  - **Shopper:** browses catalogs across stores, manages a cart, and checks out.
- **Reactive state management:** modular state containers using `MultiProvider` and `ChangeNotifierProvider` (`AuthProvider`, `CartProvider`, `ThemeProvider`, `LocaleProvider`).
- **Two languages and themes:** English and Urdu localization through `.arb` translation files, with dark and light themes that switch at runtime.
- **Mall bulletin:** an announcements system for promotions and events.
