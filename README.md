# SUPY Learn

A modern Arabic learning platform with an emerald falcon identity, a responsive RTL frontend, and a SUPY-first backend foundation.

[![Frontend](https://img.shields.io/badge/Frontend-HTML%20%2F%20CSS%20%2F%20JS-13875a)](#) [![Domain](https://img.shields.io/badge/Domain-SUPY-0b5c3d)](backend/supy/catalog.supy) [![Database](https://img.shields.io/badge/Schema-SQLite-2f855a)](backend/migrations/001_initial_schema.sql) [![Status](https://img.shields.io/badge/API-Not%20live%20yet-orange)](backend/API-CONTRACT.md)

## Brand and interface

- Uses the SUPY Learn falcon-inspired mark as the main brand asset and favicon.
- Arabic-first RTL layout, Cairo typography, responsive navigation, and learning pathways.
- Emerald, deep forest, and warm neutral palette.
- Accessibility basics: skip link, semantic sections, reduced-motion support, and mobile navigation state.

## Stack

| Layer | Current state |
|---|---|
| Frontend | HTML5, CSS3, Vanilla JavaScript — deployed |
| SUPY domain | SUPY source scaffold — not yet an HTTP service |
| Database | SQLite schema migration — defined, not connected |
| HTTP API | Versioned contract — planned, not live |
| Hosting | Vercel serves the static frontend |

## Backend foundation

The initial schema models users/roles, categories, courses, lessons, enrollments, lesson progress, and revocable sessions. See [backend/API-CONTRACT.md](backend/API-CONTRACT.md) for endpoint contracts and runtime milestones.

**Honest deployment boundary:** login, course publishing, enrollments, and progress tracking are not operational until the SUPY runtime has function parameters/imports, a host ABI, HTTP adapter, SQLite driver, and integration tests. No fake demo endpoints are presented as working backend functionality.

## Run frontend

Open `index.html` or serve the repository root with a static web server.

## Project structure

```
.
├── assets/
│   └── supy-learn-logo.svg
├── backend/
│   ├── migrations/
│   │   └── 001_initial_schema.sql
│   ├── supy/
│   │   └── catalog.supy
│   └── API-CONTRACT.md
├── index.html
├── styles.css
├── app.js
└── README.md
```

Built for the SUPY ecosystem.
