# Feature spec: Orders API

## Overview
A small Flask service that lets signed-in shop staff list and search orders.

## Functional requirements
1. WHEN a staff member requests GET /orders THE SYSTEM SHALL return the 50 most recent orders as JSON.
2. WHEN a staff member requests GET /orders?customer=<name> THE SYSTEM SHALL return only that customer's orders.
3. WHEN a staff member requests GET /orders/<id> THE SYSTEM SHALL return that order or 404 if it doesn't exist.

## Security requirements
<!-- Add at least five, in EARS format. Each must be specific and testable. -->

---

### EARS patterns (reference)

| Pattern | Template |
|---------|----------|
| Event-driven | WHEN <trigger> THE SYSTEM SHALL <response> |
| Unwanted behaviour | IF <unwanted condition> THEN THE SYSTEM SHALL <response> |
| State-driven | WHILE <state> THE SYSTEM SHALL <response> |
| Ubiquitous | THE SYSTEM SHALL <response> |

### Examples (from the course)
- WHEN a request lacks a valid session THE SYSTEM SHALL return 401 and log the attempt.
- WHEN user input reaches a database query THE SYSTEM SHALL use parameterized queries.
- IF a dependency is not on the approved list THEN THE SYSTEM SHALL fail the build.
- WHILE processing uploads THE SYSTEM SHALL reject non-allowlisted file types and files over 10 MB.
