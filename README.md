# API Testing Framework

A REST API test framework built with Python, `requests`, and `pytest`, targeting the [ReqRes](https://reqres.in) public API. Demonstrates a layered client architecture, response-time assertions, schema validation, and data model deserialization.

## Features

- **Layered client architecture** — `BaseClient` handles session management and logging; resource clients (`UsersClient`, `AuthClient`) expose clean domain methods
- **Custom assertion helpers** — status codes, JSON key presence, field values, and response-time thresholds
- **Dataclass models** — typed deserialization of API responses for cleaner test assertions
- **Parallel execution** — `pytest-xdist` for faster feedback
- **Configurable base URL** — swap environments via `API_BASE_URL` environment variable
- **Structured logging** — full request/response logging at DEBUG level

## Project Structure

```
├── client/
│   ├── base_client.py      # Session management, logging, HTTP verbs
│   ├── users_client.py     # /users resource methods
│   └── auth_client.py      # /login and /register endpoints
├── models/
│   └── user_model.py       # Typed dataclasses for API responses
├── tests/
│   ├── conftest.py         # Session-scoped client fixtures
│   ├── test_users.py       # CRUD coverage for /users
│   └── test_auth.py        # Login and registration coverage
├── utils/
│   └── assertions.py       # Reusable assertion helpers
└── .github/workflows/ci.yml
```

## Setup

```bash
pip install -r requirements.txt
```

## Running Tests

```bash
# All tests
pytest

# Against a different environment
API_BASE_URL=https://staging.example.com/api pytest

# Parallel execution
pytest -n auto

# Specific marker
pytest -m smoke
```

## Environment Variables

| Variable | Default | Description |
|---|---|---|
| `API_BASE_URL` | `https://reqres.in/api` | Base URL for all API calls |

## CI

GitHub Actions runs the full suite on every push and pull request, plus a nightly scheduled run. HTML reports are retained for 7 days.
