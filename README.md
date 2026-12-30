# SUPY Learn

**An institutional learning platform powered by a web frontend and the SUPY language backend.**

[![Frontend](https://img.shields.io/badge/Frontend-HTML%20%2F%20CSS%20%2F%20JS-2563eb)](#) [![Backend](https://img.shields.io/badge/Backend-SUPY-10263d)](backend/API-CONTRACT.md) [![Status](https://img.shields.io/badge/Status-Foundation%20build-orange)](#current-backend-status) [![License](https://img.shields.io/badge/License-TBD-lightgrey)](#)

## Vision

SUPY Learn makes course discovery clear and accessible through a calm, modern institutional interface.

## Interface

- Responsive institutional navigation with About, Programs, News, Contact, and Login.
- Hero section with a clear message and two independent learning tracks.
- Three key platform statistics.
- Three editorial news cards with category, date, summary, and read-more link.
- Multi-column institutional footer with academic services and quality commitment.
- Accessible mobile navigation and reduced-motion support.

## Technology

| Layer | Technology |
|---|---|
| Frontend | HTML5, CSS3, Vanilla JavaScript |
| Backend domain logic | SUPY |
| API boundary | Documented REST contract |
| Persistence | Planned SQLite adapter after SUPY runtime support |

## Run the frontend

Open `index.html` in a browser, or serve this directory with any static file host.

## Current backend status

The SUPY catalog domain scaffold uses only language features documented in the current SUPY bootstrap specification. The language does not yet support HTTP, database drivers, filesystem access, imports, or parameterized functions. For that reason, API routes are documented but not represented as live services. See [backend/API-CONTRACT.md](backend/API-CONTRACT.md).

## Project structure

```
.
├── index.html
├── styles.css
├── app.js
├── backend/
│   ├── catalog.supy
│   └── API-CONTRACT.md
└── README.md
```

## Roadmap

- [x] Institutional responsive landing page
- [x] Continuing education and degree program tracks
- [x] Statistics and latest news grid
- [x] Academic footer and accessibility basics
- [x] SUPY domain logic foundation
- [x] API contract and production security requirements
- [ ] SUPY function parameters and module imports
- [ ] SUPY HTTP server adapter
- [ ] SUPY SQLite driver and course persistence
- [ ] Authentication, learner dashboard, and course enrollment
- [ ] End-to-end tests against the SUPY runtime

## Content note

The statistics and news stories in the landing page are illustrative starter content, not verified institutional metrics or official announcements. Replace them with real platform data before public launch.

---
Built for the SUPY ecosystem.
