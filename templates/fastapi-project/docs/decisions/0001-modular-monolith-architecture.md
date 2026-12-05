# ADR-0001: Modular Monolith Architecture

- **Status:** Accepted
- **Date:** 2026-12-05

## Context

We need a reusable FastAPI starter that supports rapid development for small services while remaining structured enough to scale into multiple domain modules.

## Decision

Adopt a modular monolith layout with strict separation between `api/`, `schemas/`, `services/`, `repositories/`, `models/`, and `core/`, plus `modules/` for future domain isolation.

## Consequences

- **Positive:** Clear boundaries, easy unit/integration testing via dependency injection, and low operational overhead compared to premature microservices.
- **Negative:** Requires discipline to avoid cross-layer shortcuts (e.g., DB queries in routes).
