# SUPY Learn API & Backend Foundation

## Status

This repository now contains a relational SQLite schema and a SUPY domain module scaffold. **The API is not live yet.** No registration, login, course upload, or learner data endpoint is deployed. The production Vercel target currently serves the static frontend only.

The intended production backend remains SUPY. Do not silently substitute a Node/Python service and label it SUPY.

## Data model

The initial SQLite migration defines users with learner/instructor/admin roles, categories, instructor-owned courses, ordered lessons, enrollments, lesson progress, and revocable sessions. Session tokens are stored as hashes, never raw tokens. Prices are integer minor units (for EGP, piastres).

## Planned HTTP API

All endpoints are versioned under `/api/v1`.

| Method | Route | Access | Purpose |
|---|---|---|---|
| GET | `/health` | Public | Runtime and service health |
| GET | `/catalog` | Public | Published courses with pagination/filtering |
| GET | `/catalog/:slug` | Public | Published course and ordered lessons |
| POST | `/auth/register` | Public | Register learner |
| POST | `/auth/login` | Public | Create session |
| POST | `/auth/logout` | Learner | Revoke current session |
| GET | `/learners/me` | Learner | Current profile |
| GET | `/learners/me/enrollments` | Learner | Enrolled courses and progress |
| PUT | `/learners/me/progress/:lessonId` | Learner | Update own lesson progress |
| POST | `/instructor/courses` | Instructor | Create draft course |
| PATCH | `/instructor/courses/:id` | Owner/admin | Update owned course |
| POST | `/instructor/courses/:id/publish` | Owner/admin | Publish after validation |

These are contracts, not implemented endpoints.

## Runtime milestones

1. Extend SUPY with function parameters and module imports.
2. Define a stable C++ host ABI for HTTP request/response, JSON, SQLite prepared statements, clock, and secure random.
3. Implement an HTTP adapter that invokes SUPY domain handlers; keep SQL parameterized.
4. Add migrations and repository functions, then auth/session handling.
5. Add integration tests that launch the real SUPY runtime and exercise each route.
6. Deploy the SUPY runtime on a host that supports its compiled target. Vercel's current static deployment does not execute this SUPY service.

## Security gates

- Store only strong password hashes (Argon2id or another vetted algorithm), never plaintext.
- Use parameterized SQL exclusively.
- Enforce role and resource ownership on every instructor endpoint.
- Rate-limit registration/login; normalize email; return generic login failures.
- Use HTTPS-only, HttpOnly, Secure, SameSite cookies for browser sessions and CSRF protection for cookie-authenticated writes.
- Validate upload MIME, size, ownership, and storage permissions server-side.
- Keep signing keys and storage credentials out of Git and frontend bundles.
- Add audit events for instructor/admin changes and session revocation.

## Local schema check

The SQL migration creates tables and indexes only; it does not create an HTTP server or make the API live.
