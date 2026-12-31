# Python Expert Challenges | SoroushTechCraft

![SoroushTechCraft](https://img.shields.io/badge/SOROUSH%20TECH%20CRAFT-Black%20%2F%20Emerald-00E676?style=for-the-badge&labelColor=111111) ![Curriculum](https://img.shields.io/badge/Python%20Challenges-Advanced%20%E2%86%92%20Research-00C853?style=for-the-badge&labelColor=111111)

This repository is a growing collection of demanding Python exercises. The plan is to build a 300-challenge curriculum, from Advanced work to research-oriented problems. Each published exercise comes with a clear contract, a reference implementation, and tests that let you check the important cases yourself.

The point is to understand the engineering decisions behind the code—not just to make the tests pass.

**Languages:** [English](README.md) · [فارسی](README.fa.md) · [Русский](README.ru.md)

## Repository snapshot

| Metric | Current status |
|---|---:|
| Fully completed challenges (guides, implementation and tests committed; CI pending) | **43** |
| New implementations with passing pytest, final lint check pending (PY-034–PY-043) | **10** |
| Test cases passed in latest pytest run | **209** |
| Additional exercise briefs (PY-024–PY-123) | **100** |
| New project and exercise specifications (PY-124–PY-173) | **50** |
| Long-term curriculum target | **300** |

The 50-item [Project Lab](challenges/PROJECT-LAB-124-173.md) expands the practice track across algorithms, software architecture, concurrency, networking, databases, defensive security, testing, data/ML, compiler tooling, and capstone systems. These are specifications—not completed implementations—and do not change the completed count.

## Getting started

If you are new to the repository, begin with the [Persian learning guide](docs/learning-guide.fa.md). For each challenge, try this sequence:

1. Read the requirements and write down what the function or component must guarantee.
2. Identify assumptions, edge cases, and invariants before opening the solution.
3. Sketch at least one alternative design and consider where it would fail.
4. Implement your own version, then compare it with the reference.
5. Run the tests and add cases that reflect questions you still have.
6. Check the complexity and the limitations that matter outside a test environment.

If you teach Python, you can give students the problem statement first and keep the reference implementation for the later review.

## Publication status

**43 of 300 planned challenges have complete guides, reference implementations and tests committed; the latest batch's CI is pending.** A challenge is counted only when its statement, implementation, and tests are all present. The [catalog](challenges/README.md) is the source of truth for the current count. The latest full pytest run collected 209 tests and all passed. Ruff then reported one import-spacing issue in `solutions/PY_047/solution.py`; that issue was corrected in commit `cf1fed7`. A fresh CI run for that correction has not yet been observed.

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

## Difficulty levels

- **Advanced:** several advanced concepts under explicit constraints.
- **Expert:** correctness depends on invariants, failure handling, concurrency, or resource management.
- **Master:** system-level design with careful trade-off analysis.
- **Research:** an open or experimental problem with a reproducible method.

Beginner exercises are outside the scope of this collection. The planned mix per domain is 5 Advanced, 7 Expert, 5 Master, and 3 Research challenges.

## Published challenges

| ID | Topic | Materials |
|---|---|---|
| PY-001 | Async priority queue with starvation resistance | [Problem and walkthrough](challenges/06-asyncio/PY-001.md) · [Code](solutions/PY_001/solution.py) · [Tests](tests/test_py001.py) |
| PY-002 | Thread-safe TTL cache with single-flight loading | [Problem and walkthrough](challenges/07-memory-performance/PY-002.md) · [Code](solutions/PY_002/solution.py) · [Tests](tests/test_py002.py) |
| PY-003 | Validated descriptor with per-instance defaults | [EN](challenges/01-python-internals/PY-003.en.md) · [FA](challenges/01-python-internals/PY-003.fa.md) · [RU](challenges/01-python-internals/PY-003.ru.md) · [Code](solutions/PY_003/solution.py) · [Tests](tests/test_py003.py) |
| PY-004 | Stable, deterministic topological ordering | [EN](challenges/04-algorithms/PY-004.en.md) · [FA](challenges/04-algorithms/PY-004.fa.md) · [RU](challenges/04-algorithms/PY-004.ru.md) · [Code](solutions/PY_004/solution.py) · [Tests](tests/test_py004.py) |
| PY-005 | Pure exponential retry schedule with bounded jitter | [EN](challenges/03-functional/PY-005.en.md) · [FA](challenges/03-functional/PY-005.fa.md) · [RU](challenges/03-functional/PY-005.ru.md) · [Code](solutions/PY_005/solution.py) · [Tests](tests/test_py005.py) |
| PY-006 | Linearizable one-shot result cell | [EN](challenges/05-concurrency/PY-006.en.md) · [FA](challenges/05-concurrency/PY-006.fa.md) · [RU](challenges/05-concurrency/PY-006.ru.md) · [Code](solutions/PY_006/solution.py) · [Tests](tests/test_py006.py) |
| PY-007 | Streaming JSON Lines decoder with bounded memory | [EN](challenges/14-data-science/PY-007.en.md) · [FA](challenges/14-data-science/PY-007.fa.md) · [RU](challenges/14-data-science/PY-007.ru.md) · [Code](solutions/PY_007/solution.py) · [Tests](tests/test_py007.py) |
| PY-008 | Length-prefixed binary frame decoder | [EN](challenges/09-networking/PY-008.en.md) · [FA](challenges/09-networking/PY-008.fa.md) · [RU](challenges/09-networking/PY-008.ru.md) · [Code](solutions/PY_008/solution.py) · [Tests](tests/test_py008.py) |
| PY-009 | Inheritance-safe validated descriptors | [EN](challenges/02-oop/PY-009.en.md) · [FA](challenges/02-oop/PY-009.fa.md) · [RU](challenges/02-oop/PY-009.ru.md) · [Code](solutions/PY_009/solution.py) · [Tests](tests/test_py009.py) |
| PY-010 | Process-local thread-safe idempotent outbox | [EN](challenges/08-design-patterns/PY-010.en.md) · [FA](challenges/08-design-patterns/PY-010.fa.md) · [RU](challenges/08-design-patterns/PY-010.ru.md) · [Code](solutions/PY_010/solution.py) · [Tests](tests/test_py010.py) |
| PY-011 | Optimistic concurrency control with SQLite | [EN](challenges/11-databases/PY-011.en.md) · [FA](challenges/11-databases/PY-011.fa.md) · [RU](challenges/11-databases/PY-011.ru.md) · [Code](solutions/PY_011/solution.py) · [Tests](tests/test_py011.py) |
| PY-012 | Cross-platform archive path traversal defense | [EN](challenges/12-security/PY-012.en.md) · [FA](challenges/12-security/PY-012.fa.md) · [RU](challenges/12-security/PY-012.ru.md) · [Code](solutions/PY_012/solution.py) · [Tests](tests/test_py012.py) |
| PY-013 | Deterministic fault injection for recovery testing | [EN](challenges/13-testing/PY-013.en.md) · [FA](challenges/13-testing/PY-013.fa.md) · [RU](challenges/13-testing/PY-013.ru.md) · [Code](solutions/PY_013/solution.py) · [Tests](tests/test_py013.py) |
| PY-014 | Bounded idempotency-key registry with atomic claims | [EN](challenges/10-distributed-systems/PY-014.en.md) · [FA](challenges/10-distributed-systems/PY-014.fa.md) · [RU](challenges/10-distributed-systems/PY-014.ru.md) · [Code](solutions/PY_014/solution.py) · [Tests](tests/test_py014.py) |
| PY-015 | Pratt parser with explicit precedence and source positions | [EN](challenges/15-compiler-tooling/PY-015.en.md) · [FA](challenges/15-compiler-tooling/PY-015.fa.md) · [RU](challenges/15-compiler-tooling/PY-015.ru.md) · [Code](solutions/PY_015/solution.py) · [Tests](tests/test_py015.py) |
| PY-016 | Streaming quantile estimation with the P² algorithm | [EN](challenges/14-data-science/PY-016.en.md) · [FA](challenges/14-data-science/PY-016.fa.md) · [RU](challenges/14-data-science/PY-016.ru.md) · [Code](solutions/PY_016/solution.py) · [Tests](tests/test_py016.py) |
| PY-017 | Weak identity map with ABA-safe object lifetime | [EN](challenges/01-python-internals/PY-017.en.md) · [FA](challenges/01-python-internals/PY-017.fa.md) · [RU](challenges/01-python-internals/PY-017.ru.md) · [Code](solutions/PY_017/solution.py) · [Tests](tests/test_py017.py) |
| PY-018 | Descriptor dependency graph with cycle detection | [EN](challenges/02-oop/PY-018.en.md) · [FA](challenges/02-oop/PY-018.fa.md) · [RU](challenges/02-oop/PY-018.ru.md) · [Code](solutions/PY_018/solution.py) · [Tests](tests/test_py018.py) |
| PY-019 | Stable K-Way Merge for Sorted Streams | [EN](challenges/04-algorithms/PY-019.en.md) · [FA](challenges/04-algorithms/PY-019.fa.md) · [RU](challenges/04-algorithms/PY-019.ru.md) · [Code](solutions/PY_019/solution.py) · [Tests](tests/test_py019.py) |
| PY-020 | Bounded Async Map with Ordered Results | [EN](challenges/06-asyncio/PY-020.en.md) · [FA](challenges/06-asyncio/PY-020.fa.md) · [RU](challenges/06-asyncio/PY-020.ru.md) · [Code](solutions/PY_020/solution.py) · [Tests](tests/test_py020.py) |
| PY-021 | Symlink-Aware Filesystem Containment | [EN](challenges/12-security/PY-021.en.md) · [FA](challenges/12-security/PY-021.fa.md) · [RU](challenges/12-security/PY-021.ru.md) · [Code](solutions/PY_021/solution.py) · [Tests](tests/test_py021.py) |
| PY-022 | Transactional SQLite Lease Queue | [EN](challenges/11-databases/PY-022.en.md) · [FA](challenges/11-databases/PY-022.fa.md) · [RU](challenges/11-databases/PY-022.ru.md) · [Code](solutions/PY_022/solution.py) · [Tests](tests/test_py022.py) |
| PY-023 | Deterministic Circuit Breaker State Machine | [EN](challenges/13-testing/PY-023.en.md) · [FA](challenges/13-testing/PY-023.fa.md) · [RU](challenges/13-testing/PY-023.ru.md) · [Code](solutions/PY_023/solution.py) · [Tests](tests/test_py023.py) |
| PY-024 | Per-instance cached descriptor with explicit invalidation | [EN](challenges/01-python-internals/PY-024.en.md) · [FA](challenges/01-python-internals/PY-024.fa.md) · [RU](challenges/01-python-internals/PY-024.ru.md) · [Code](solutions/PY_024/solution.py) · [Tests](tests/test_py024.py) |
| PY-025 | Metaclass for inherited public API collision validation | [EN](challenges/02-oop/PY-025.en.md) · [FA](challenges/02-oop/PY-025.fa.md) · [RU](challenges/02-oop/PY-025.ru.md) · [Code](solutions/PY_025/solution.py) · [Tests](tests/test_py025.py) |
| PY-026 | Immutable class metadata with inheritance-safe merging | [EN](challenges/01-python-internals/PY-026.en.md) · [FA](challenges/01-python-internals/PY-026.fa.md) · [RU](challenges/01-python-internals/PY-026.ru.md) · [Code](solutions/PY_026/solution.py) · [Tests](tests/test_py026.py) |
| PY-027–PY-030 | Weak observer registry, copy-on-write config, thread-safe lazy loader, signature validation | [EN](challenges/01-python-internals/PY-027-030.en.md) · [FA](challenges/01-python-internals/PY-027-030.fa.md) · [RU](challenges/01-python-internals/PY-027-030.ru.md) · [Code](solutions/advanced_bank.py) · [Tests](tests/test_advanced_bank.py) |
| PY-031 | Slots-compatible memoized property | [EN](challenges/01-python-internals/PY-031.en.md) · [FA](challenges/01-python-internals/PY-031.fa.md) · [RU](challenges/01-python-internals/PY-031.ru.md) · [Code](solutions/PY_031/solution.py) · [Tests](tests/test_py031.py) |
| PY-032 | Thread-safe weak identity map for unhashable keys | [EN](challenges/01-python-internals/PY-032.en.md) · [FA](challenges/01-python-internals/PY-032.fa.md) · [RU](challenges/01-python-internals/PY-032.ru.md) · [Code](solutions/PY_032/solution.py) · [Tests](tests/test_py032.py) |
| PY-033 | Nested context-local settings with ContextVar | [EN](challenges/01-python-internals/PY-033.en.md) · [FA](challenges/01-python-internals/PY-033.fa.md) · [RU](challenges/01-python-internals/PY-033.ru.md) · [Code](solutions/PY_033/solution.py) · [Tests](tests/test_py033.py) |
| PY-034 | Indexed Min-Heap with O(log n) key updates | [EN](challenges/04-algorithms/PY-034-043.en.md) · [FA](challenges/04-algorithms/PY-034-043.fa.md) · [RU](challenges/04-algorithms/PY-034-043.ru.md) · [Code](solutions/py034_043.py) · [Tests](tests/test_py034_043.py) · CI pending |
| PY-035 | Least-Frequently-Used (LFU) Cache | [EN](challenges/04-algorithms/PY-034-043.en.md) · [FA](challenges/04-algorithms/PY-034-043.fa.md) · [RU](challenges/04-algorithms/PY-034-043.ru.md) · [Code](solutions/py034_043.py) · [Tests](tests/test_py034_043.py) · CI pending |
| PY-036 | Interval Map with Range Assignment | [EN](challenges/04-algorithms/PY-034-043.en.md) · [FA](challenges/04-algorithms/PY-034-043.fa.md) · [RU](challenges/04-algorithms/PY-034-043.ru.md) · [Code](solutions/py034_043.py) · [Tests](tests/test_py034_043.py) · CI pending |
| PY-037 | External Merge Sort | [EN](challenges/04-algorithms/PY-034-043.en.md) · [FA](challenges/04-algorithms/PY-034-043.fa.md) · [RU](challenges/04-algorithms/PY-034-043.ru.md) · [Code](solutions/py034_043.py) · [Tests](tests/test_py034_043.py) · CI pending |
| PY-038 | A* Shortest-Path Search | [EN](challenges/04-algorithms/PY-034-043.en.md) · [FA](challenges/04-algorithms/PY-034-043.fa.md) · [RU](challenges/04-algorithms/PY-034-043.ru.md) · [Code](solutions/py034_043.py) · [Tests](tests/test_py034_043.py) · CI pending |
| PY-039 | Longest Substring Without Repeating Characters | [EN](challenges/04-algorithms/PY-034-043.en.md) · [FA](challenges/04-algorithms/PY-034-043.fa.md) · [RU](challenges/04-algorithms/PY-034-043.ru.md) · [Code](solutions/py034_043.py) · [Tests](tests/test_py034_043.py) · CI pending |
| PY-040 | Suffix Automaton | [EN](challenges/04-algorithms/PY-034-043.en.md) · [FA](challenges/04-algorithms/PY-034-043.fa.md) · [RU](challenges/04-algorithms/PY-034-043.ru.md) · [Code](solutions/py034_043.py) · [Tests](tests/test_py034_043.py) · CI pending |
| PY-041 | Streaming Top-K | [EN](challenges/04-algorithms/PY-034-043.en.md) · [FA](challenges/04-algorithms/PY-034-043.fa.md) · [RU](challenges/04-algorithms/PY-034-043.ru.md) · [Code](solutions/py034_043.py) · [Tests](tests/test_py034_043.py) · CI pending |
| PY-042 | Rollback Disjoint-Set Union | [EN](challenges/04-algorithms/PY-034-043.en.md) · [FA](challenges/04-algorithms/PY-034-043.fa.md) · [RU](challenges/04-algorithms/PY-034-043.ru.md) · [Code](solutions/py034_043.py) · [Tests](tests/test_py034_043.py) · CI pending |
| PY-043 | Persistent Segment Tree | [EN](challenges/04-algorithms/PY-034-043.en.md) · [FA](challenges/04-algorithms/PY-034-043.fa.md) · [RU](challenges/04-algorithms/PY-034-043.ru.md) · [Code](solutions/py034_043.py) · [Tests](tests/test_py034_043.py) · CI pending |

## Development setup

Python 3.11 or newer is recommended.

```bash
python -m venv .venv
# Windows PowerShell: .venv\\Scripts\\Activate.ps1
# Linux/macOS: source .venv/bin/activate
python -m pip install -e ".[dev]"
python -m pytest -v
ruff check .
```

pytest runs the test suite, pytest-asyncio handles coroutine tests, and Ruff checks style and selected static issues. GitHub Actions runs the checks configured for the supported Python versions.

## How we approach the exercises

Correctness comes before optimization. Tests should cover ordinary input, boundaries, and failure paths. A green test suite tells you that the tested cases pass; it does not prove that a component is production-ready. Every solution should state what it does not handle as clearly as what it does.

## Further reading

- [Learning guide (Persian)](docs/learning-guide.fa.md)
- [Difficulty levels](docs/difficulty-levels.md)
- [Solution guidelines](docs/solution-guidelines.md)
- [Learning roadmap](docs/learning-roadmap.md)
- [Contributing](CONTRIBUTING.md)

MIT License.


## Additional exercise bank

100 exercise briefs, PY-024–PY-123, are tracked in the [100-exercise bank](challenges/EXERCISE-BANK-100.md). The remaining briefs are not counted as completed until their trilingual guides, implementations, tests, and CI checks are in place.

## New project lab (PY-124–PY-173)

[Browse 50 additional project and exercise specifications](challenges/PROJECT-LAB-124-173.md). These are challenge briefs, not completed implementations; they are excluded from the published-completion count until reference solutions, tests, and CI verification are added.


## Functional programming challenges (PY-044–PY-048)

- [PY-044 — Map/Filter/Take Transducers](challenges/03-functional/PY-044.en.md) · [FA](challenges/03-functional/PY-044.fa.md) · [RU](challenges/03-functional/PY-044.ru.md) · [Code](solutions/PY_044/solution.py) · [Tests](tests/test_py044.py)
- [PY-045 — Bounded Memoization with Typed Cache Keys](challenges/03-functional/PY-045.en.md) · [FA](challenges/03-functional/PY-045.fa.md) · [RU](challenges/03-functional/PY-045.ru.md) · [Code](solutions/PY_045/solution.py) · [Tests](tests/test_py045.py)
- [PY-046 — Retry Combinator with Injected Clock and Jitter](challenges/03-functional/PY-046.en.md) · [FA](challenges/03-functional/PY-046.fa.md) · [RU](challenges/03-functional/PY-046.ru.md) · [Code](solutions/PY_046/solution.py) · [Tests](tests/test_py046.py)
- [PY-047 — Typed-Failure Short-Circuit Pipeline](challenges/03-functional/PY-047.en.md) · [FA](challenges/03-functional/PY-047.fa.md) · [RU](challenges/03-functional/PY-047.ru.md) · [Code](solutions/PY_047/solution.py) · [Tests](tests/test_py047.py)
- [PY-048 — Streaming Groupby for Non-Contiguous Keys](challenges/03-functional/PY-048.en.md) · [FA](challenges/03-functional/PY-048.fa.md) · [RU](challenges/03-functional/PY-048.ru.md) · [Code](solutions/PY_048/solution.py) · [Tests](tests/test_py048.py)


## PY-059–PY-063 — Concurrency Engineering

- [PY-059 — Cancellation-Safe Async Resource Pool](challenges/05-concurrency/PY-059.en.md) · [EN](challenges/05-concurrency/PY-059.en.md) · [FA](challenges/05-concurrency/PY-059.fa.md) · [RU](challenges/05-concurrency/PY-059.ru.md) · [Code](solutions/py059_063.py) · [Tests](tests/test_py059_063.py) — Expert
- [PY-060 — Wait-for Graph Deadlock Detector](challenges/05-concurrency/PY-060.en.md) · [EN](challenges/05-concurrency/PY-060.en.md) · [FA](challenges/05-concurrency/PY-060.fa.md) · [RU](challenges/05-concurrency/PY-060.ru.md) · [Code](solutions/py059_063.py) · [Tests](tests/test_py059_063.py) — Research
- [PY-061 — Token Bucket with an Injected Monotonic Clock](challenges/05-concurrency/PY-061.en.md) · [EN](challenges/05-concurrency/PY-061.en.md) · [FA](challenges/05-concurrency/PY-061.fa.md) · [RU](challenges/05-concurrency/PY-061.ru.md) · [Code](solutions/py059_063.py) · [Tests](tests/test_py059_063.py) — Advanced
- [PY-062 — Per-Key Lock Map with Safe Eviction](challenges/05-concurrency/PY-062.en.md) · [EN](challenges/05-concurrency/PY-062.en.md) · [FA](challenges/05-concurrency/PY-062.fa.md) · [RU](challenges/05-concurrency/PY-062.ru.md) · [Code](solutions/py059_063.py) · [Tests](tests/test_py059_063.py) — Master
- [PY-063 — Deterministic Work-Stealing Scheduler Simulator](challenges/05-concurrency/PY-063.en.md) · [EN](challenges/05-concurrency/PY-063.en.md) · [FA](challenges/05-concurrency/PY-063.fa.md) · [RU](challenges/05-concurrency/PY-063.ru.md) · [Code](solutions/py059_063.py) · [Tests](tests/test_py059_063.py) — Research

Committed guides, implementations and tests: **43 of 300**. CI is checked separately.
