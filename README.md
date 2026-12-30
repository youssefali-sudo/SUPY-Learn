# SUPY Learn

An Arabic-first learning platform with a modern emerald falcon identity and a SUPY-oriented backend foundation.

[![Frontend](https://img.shields.io/badge/Frontend-HTML%20%2F%20CSS%20%2F%20JS-13875a)](#) [![Database](https://img.shields.io/badge/Database-SQLite-2f855a)](backend/migrations/001_initial_schema.sql) [![Schema tests](https://img.shields.io/badge/Schema%20tests-4-13875a)](backend/tests/test_schema.py) [![API](https://img.shields.io/badge/API-not%20live-orange)](backend/API-CONTRACT.md)

## Brand and interface
- Updated falcon emblem, derived from the original SUPY Learn bird mark.
- Arabic-first RTL layout, Cairo typography, responsive navigation.
- Emerald, deep forest, and warm neutral palette.
- Semantic sections, skip link, and reduced-motion support.

## Backend status

| Layer | Status |
|---|---|
| Static frontend | Deployed on Vercel |
| SQLite schema | Four migrations with learner-state and progress guardrails |
| Schema tests | 12 Python unittest cases |
| SUPY domain module | Bootstrap-compatible source scaffold |
| HTTP API | OpenAPI 3.1 contract; service not live |
| Authentication and course operations | Not live |

The database includes users/roles, categories, courses, lessons, enrollments, progress, sessions, course reviews, audit events, and password-reset token hashes. Reviews are restricted to enrolled learners by a database trigger. Reset tokens are represented by unique hashes, not raw tokens.

**Runtime boundary:** the current SUPY language/runtime still needs the host integration required for HTTP, secure token generation, password hashing, and SQLite prepared statements. This repository does not claim that login, uploads, or course management are operational. The Vercel deployment serves the static frontend only.

## Run schema tests

    python -m unittest discover -s backend/tests -v

## Project structure

    assets/supy-learn-logo.svg
    backend/API-CONTRACT.md
    backend/migrations/001_initial_schema.sql
    backend/migrations/002_learning_operations.sql
    backend/tests/test_schema.py
    backend/supy/catalog.supy
    index.html
    styles.css
    app.js

