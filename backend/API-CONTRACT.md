# SUPY Learn API & Backend Foundation

## Status

The SQLite schema and SUPY domain source scaffold are versioned in this repository. **The HTTP API is not live.** Vercel currently serves the static frontend only. The intended backend remains SUPY; do not silently replace it with a Node/Python server and label that service SUPY.

## Data model

- users: learner, instructor, and admin identities.
- categories, courses, lessons: course catalog and ordered learning content.
- enrollments, lesson_progress: learner access and progress.
- sessions: revocable session records storing token hashes.
- course_reviews: one review per enrolled learner/course; rating 1–5; database trigger checks enrollment.
- audit_events: actor/action/resource trail; actor deletion preserves the event with a null actor.
- password_reset_tokens: unique token hashes with expiry and consumption timestamps; raw reset tokens must never be stored.

Apply migrations in ascending order: `001_initial_schema.sql`, `002_learning_operations.sql`, then `003_access_integrity.sql`, and `004_learner_state_guardrails.sql`. The third migration blocks enrollment in unpublished courses, requires an active enrollment for lesson progress writes, and checks enrollment again when a review is edited. The fourth migration blocks enrollment by suspended/non-learner accounts, blocks reactivation against draft courses, and re-checks access on progress updates.

Run schema tests from repository root: python -m unittest discover -s backend/tests -v

## Planned HTTP API

All routes are versioned under /api/v1.

| Method | Route | Access | Purpose |
|---|---|---|---|
| GET | /health | Public | Runtime and service health |
| GET | /catalog | Public | Published courses with pagination/filtering |
| GET | /catalog/:slug | Public | Published course and ordered lessons |
| POST | /auth/register | Public | Register learner |
| POST | /auth/login | Public | Create session |
| POST | /auth/logout | Learner | Revoke current session |
| GET | /learners/me | Learner | Current profile |
| GET | /learners/me/enrollments | Learner | Enrolled courses and progress |
| PUT | /learners/me/progress/:lessonId | Learner | Update own lesson progress |
| POST | /instructor/courses | Instructor | Create draft course |
| PATCH | /instructor/courses/:id | Owner/admin | Update owned course |
| POST | /instructor/courses/:id/publish | Owner/admin | Publish after validation |
| POST | /catalog/:slug/reviews | Enrolled learner | Create or update course review |

These routes are contracts, not implemented endpoints.

## Runtime milestones

1. Complete SUPY function parameters and module imports.
2. Define the C++ host ABI for HTTP request/response, JSON, SQLite prepared statements, clock, cryptographic random, and password hashing.
3. Implement an HTTP adapter that invokes SUPY handlers; SQL must be parameterized.
4. Add repository functions, authentication/session lifecycle, and authorization checks.
5. Run integration tests against the compiled SUPY runtime.
6. Deploy the SUPY service on a host that supports its compiled target.

## Security requirements

- Use a vetted password hash such as Argon2id; never store plaintext passwords.
- Store only hashes of session and password-reset tokens.
- Enforce token expiry and one-time reset-token consumption.
- Use parameterized SQL exclusively.
- Enforce role and resource ownership on every instructor endpoint.
- Rate-limit registration/login and return generic login failures.
- Use HTTPS-only, HttpOnly, Secure, SameSite cookies and CSRF protection for cookie-authenticated writes.
- Validate upload MIME, size, ownership, and storage permissions server-side.
- Keep secrets out of Git and frontend bundles.
- Record sensitive instructor/admin changes in audit_events.


## Machine-readable contract

The OpenAPI 3.1 description is maintained in [`openapi.yaml`](./openapi.yaml). It specifies request/response shapes, role boundaries, cookie-session authentication, pagination, and expected error responses. The server URL is intentionally a placeholder until the SUPY HTTP runtime is deployed. The YAML is a contract, not a running API.
