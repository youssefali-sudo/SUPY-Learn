# SUPY Learn API Contract

This contract defines the intended boundary between the HTML/CSS/JavaScript frontend and the SUPY backend.

## Current implementation boundary

The SUPY language bootstrap currently supports basic typed values, expressions, conditionals, loops, and zero-argument functions. It does **not** yet implement HTTP/network APIs, filesystem/process APIs, imports, SQL execution, or function parameters.

Therefore:
- `catalog.supy` contains real SUPY domain constants and zero-argument accessors that fit the implemented language subset.
- This repository does not claim to run an HTTP server or persist course data yet.
- The routes below are a forward-compatible API contract, not live endpoints.
- Do not replace the SUPY domain backend with a Node/Python backend and describe it as SUPY.

## Planned routes

| Method | Route | Purpose |
|---|---|---|
| GET | `/api/v1/health` | Backend health and runtime version |
| GET | `/api/v1/catalog` | Public course catalog |
| GET | `/api/v1/catalog/:id` | Course details |
| POST | `/api/v1/auth/register` | Create learner account |
| POST | `/api/v1/auth/login` | Start learner session |
| GET | `/api/v1/learners/me` | Current learner profile |
| GET | `/api/v1/news` | Latest platform news |

## Example catalog response

```json
{
  "platform": "SUPY Learn",
  "tracks": [
    { "id": "continuing-education", "title": "Continuing Education" },
    { "id": "degree-programs", "title": "Degree Programs" }
  ],
  "courses": []
}
```

## Security requirements before production

- Hash passwords with a modern password-hashing algorithm; never store plaintext passwords.
- Validate and normalize all input on the server.
- Use parameterized database queries.
- Keep session secrets and signing keys in environment variables.
- Apply authorization checks to learner and instructor resources.
- Add rate limiting, CSRF protection where cookie sessions are used, and audit logging.
- Never put private keys or service credentials in frontend JavaScript.

## Next runtime milestone

Implement SUPY function parameters, module imports, a stable C++ host interface, then an HTTP adapter and SQLite driver. Add integration tests that launch the SUPY runtime and exercise the routes before enabling login or learner data in the UI.
