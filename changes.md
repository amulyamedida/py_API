## Major Issues Identified

- No separation of concerns (DB logic mixed with routing)
- No input validation
- No error handling or status codes
- Passwords stored in plain text (in some cases)
- Duplicate users allowed

## Changes Made

- Restructured codebase into modular files (`routes.py`, `services.py`, etc.)
- Added input validation for user creation and login
- Enforced email uniqueness at the DB level
- Secured password storage with hashing
- Added proper HTTP status codes
- Wrote unit tests for core endpoints

## Assumptions or Trade-offs

- Kept using SQLite for simplicity and speed
- Did not implement JWT/session management due to scope
- Kept Flask instead of migrating to FastAPI to minimize overhaul

## What I Would Do With More Time

- Add JWT token-based login
- Add pagination to `/users`
- Write more tests and automate with CI
- Use SQLAlchemy for cleaner DB code
- Use environment variables for config

## AI Usage

- Used ChatGPT to plan refactoring and suggest improvements
- Manually reviewed and modified all AI-generated suggestions
