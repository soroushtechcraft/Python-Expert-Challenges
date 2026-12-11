# Python Expert Challenges | SoroushTechCraft

An engineering-focused Python curriculum targeting **300 Advanced-to-Research challenges**. The goal is not code copying: each challenge teaches students to analyze constraints, define invariants, compare designs, implement correctly, and validate behavior with tests.

**Languages:** [English](README.md) · [فارسی](README.fa.md) · [Русский](README.ru.md)

## How to study this repository

Start with the [comprehensive Persian learning guide](docs/learning-guide.fa.md). For every challenge:

1. Read the problem and constraints; restate the expected contract.
2. Identify prerequisites, assumptions, and invariants.
3. Compare alternative approaches before reading the reference code.
4. Study the implementation and explain each important design choice.
5. Run the tests and add at least two tests of your own.
6. Review complexity and operational limitations.

Instructors can initially share only the problem statement, then use the reference solution for code review. The reference is a design to understand and critique, not code to copy blindly.

## Publication status

**8 of the 300 planned challenges are currently published.** See the [challenge catalog](challenges/README.md) for the actual count. A challenge counts as published only when its statement, implementation, and tests are available.

## Curriculum

15 domains × 20 planned challenges:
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

## Difficulty

- **Advanced:** advanced concepts under explicit constraints.
- **Expert:** invariants, failure handling, concurrency, or resource management.
- **Master:** system-level design and explicit trade-off analysis.
- **Research:** open-ended or experimental work with reproducible methodology.

Beginner exercises are excluded. Planned distribution per domain: 5 Advanced, 7 Expert, 5 Master, 3 Research.

## What every challenge teaches

A precise problem statement; prerequisites and invariants; alternative designs with trade-offs; a complete reference implementation; automated tests; time/space complexity; operational limitations.

## Published challenges

- [PY-001 — Bounded Async Priority Queue with Starvation Resistance](challenges/06-asyncio/PY-001.md): [solution](solutions/PY_001/solution.py) · [tests](tests/test_py001.py)
- [PY-002 — Thread-Safe TTL Cache with Single-Flight Loading](challenges/07-memory-performance/PY-002.md): [solution](solutions/PY_002/solution.py) · [tests](tests/test_py002.py)

Detailed teaching walkthroughs are available on the challenge pages and in the [Persian learning guide](docs/learning-guide.fa.md).

## Development setup

Python 3.11+:

```bash
python -m venv .venv
# Windows PowerShell: .venv\\Scripts\\Activate.ps1
# Linux/macOS: source .venv/bin/activate
python -m pip install -e ".[dev]"
python -m pytest -v
ruff check .
```

pytest runs tests; pytest-asyncio supports coroutine tests; Ruff checks style and selected static issues; GitHub Actions runs configured checks across supported Python versions.

## Engineering principles

Correctness before optimization. Define invariants before coding. Test failure paths, not only happy paths. Passing tests cover specific scenarios, not every possible production condition. Read and state limitations explicitly.

See [difficulty levels](docs/difficulty-levels.md), [solution guidelines](docs/solution-guidelines.md), [learning roadmap](docs/learning-roadmap.md), and [contributing](CONTRIBUTING.md).

MIT License.


### PY-003 — Validated Descriptor with Per-Instance Defaults
[English](challenges/01-python-internals/PY-003.en.md) · [فارسی](challenges/01-python-internals/PY-003.fa.md) · [Русский](challenges/01-python-internals/PY-003.ru.md) · [code](solutions/PY_003/solution.py) · [tests](tests/test_py003.py)

### PY-004 — Deterministic Stable Topological Ordering
[English](challenges/04-algorithms/PY-004.en.md) · [فارسی](challenges/04-algorithms/PY-004.fa.md) · [Русский](challenges/04-algorithms/PY-004.ru.md) · [code](solutions/PY_004/solution.py) · [tests](tests/test_py004.py)

### PY-005 — Pure Exponential Retry Schedule with Bounded Jitter
[English](challenges/03-functional/PY-005.en.md) · [فارسی](challenges/03-functional/PY-005.fa.md) · [Русский](challenges/03-functional/PY-005.ru.md) · [code](solutions/PY_005/solution.py) · [tests](tests/test_py005.py)

### PY-006 — Linearizable One-Shot Result Cell
[English](challenges/05-concurrency/PY-006.en.md) · [فارسی](challenges/05-concurrency/PY-006.fa.md) · [Русский](challenges/05-concurrency/PY-006.ru.md) · [code](solutions/PY_006/solution.py) · [tests](tests/test_py006.py)

### PY-007 — Bounded-Memory Streaming JSON Lines Decoder
[English](challenges/14-data-science/PY-007.en.md) · [فارسی](challenges/14-data-science/PY-007.fa.md) · [Русский](challenges/14-data-science/PY-007.ru.md) · [code](solutions/PY_007/solution.py) · [tests](tests/test_py007.py)

### PY-008 — Bounded-Memory Length-Prefixed Binary Frame Decoder
[English](challenges/09-networking/PY-008.en.md) · [فارسی](challenges/09-networking/PY-008.fa.md) · [Русский](challenges/09-networking/PY-008.ru.md) · [code](solutions/PY_008/solution.py) · [tests](tests/test_py008.py)
