# System design patterns

Executable, deterministic examples of resilience and asynchronous processing patterns.

## Features
- Circuit breaker with cooldown
- TTL cache
- Event bus and idempotency
- Bounded retries and dead-letter queue

## Project structure
- `patterns.py` — pattern implementations
- `test_patterns.py` — deterministic tests

## Local setup and verification

```sh
python -m unittest -v
```

## Quality and scope

The CI workflow executes the included tests on pushes and pull requests. See the Actions tab for actual run results. This is an AI-assisted original portfolio demonstration or learning project; it uses synthetic data and does not claim production deployment.

Single-process teaching examples; real distributed systems require durable storage, concurrency control, observability and failure isolation.
