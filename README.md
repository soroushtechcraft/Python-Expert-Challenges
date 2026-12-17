# Python Expert Challenges | SoroushTechCraft

![SoroushTechCraft](https://img.shields.io/badge/SOROUSH%20TECH%20CRAFT-Black%20%2F%20Emerald-00E676?style=for-the-badge&labelColor=111111) ![Curriculum](https://img.shields.io/badge/Python%20Challenges-Advanced%20%E2%86%92%20Research-00C853?style=for-the-badge&labelColor=111111)

This repository is a growing collection of demanding Python exercises. The plan is to build a 300-challenge curriculum, from Advanced work to research-oriented problems. Each published exercise comes with a clear contract, a reference implementation, and tests that let you check the important cases yourself.

The point is to understand the engineering decisions behind the code—not just to make the tests pass.

**Languages:** [English](README.md) · [فارسی](README.fa.md) · [Русский](README.ru.md)

## New exercise backlog

100 additional exercise briefs have been added as **PY-024–PY-123**. They cover Python internals, algorithms, functional programming, concurrency, asyncio, performance, architecture, networking, distributed systems, and databases. They are design briefs, not yet counted as completed challenges: each must receive its trilingual guide, reference implementation, automated tests, and passing CI before the published count changes.

[Open the 100-exercise bank](challenges/EXERCISE-BANK-100.md).

## Publication status

**23 of 300 planned challenges are published.** A challenge is counted only when its statement, implementation, and tests are all present. The [catalog](challenges/README.md) is the source of truth for the current count.

## Curriculum

The plan covers 15 areas, with 20 challenges in each:

1. Python Internals
2. OOP, Metaclasses & Descriptors
3. Functional Programming & Decorators
4. Algorithms & Advanced Data Structures
5. Concurrency, Threading & Multiprocessing
6. Asyncio & Event-Driven Programming
7. Memory Management & Performance
8. Design Patterns & Software Architecture
9. Networking & Socket Programming
10. APIs, Distributed Systems & Microservices
11. Database Engineering & Optimization
12. Security Engineering & Secure Coding
13. Testing, Debugging & Reliability
14. Data Engineering & Scientific Computing
15. Compiler Design, Interpreters & Python Tooling

## Development setup

Python 3.11 or newer is recommended.

```bash
python -m venv .venv
python -m pip install -e ".[dev]"
python -m pytest -v
ruff check .
```

See the [challenge catalog](challenges/README.md), [learning guide](docs/learning-guide.fa.md), [difficulty levels](docs/difficulty-levels.md), [solution guidelines](docs/solution-guidelines.md), and [contributing guide](CONTRIBUTING.md).

MIT License.
