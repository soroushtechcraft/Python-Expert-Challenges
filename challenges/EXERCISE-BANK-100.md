# 100 Additional Python Expert Exercises (PY-024–PY-123)

This file tracks 100 additional exercise specifications (PY-024–PY-123). **PY-024 through PY-033 and PY-044 through PY-048 have complete trilingual guides, reference implementations and automated tests committed. CI for PY-044–PY-048 remains pending:** the latest full pytest run passed 209 tests, but Ruff found an import-spacing issue in PY-047. The issue was corrected in commit `cf1fed7`; a fresh CI result has not yet been observed. The remaining entries are problem briefs and are not counted as completed challenges until their full materials and CI checks are in place.

Completed: [PY-024](01-python-internals/PY-024.en.md) · [PY-025](02-oop/PY-025.en.md) · [PY-026](01-python-internals/PY-026.en.md) · [PY-027–PY-030](01-python-internals/PY-027-030.en.md) · [PY-031](01-python-internals/PY-031.en.md) · [PY-032](01-python-internals/PY-032.en.md) · [PY-033](01-python-internals/PY-033.en.md).

Each brief must be developed to the repository's existing standard: precise API and input/output contract; assumptions and invariants; at least two approaches with trade-offs; complete Python 3.11+ solution; tests for normal, boundary, invalid, and failure cases; complexity; operational limitations; and extension questions. Concurrency and asyncio tasks must cover cancellation and cleanup. Security-related work must document its threat model and residual risks.

| ID | Domain | Exercise brief |
|---|---|---|
| PY-024 | Python internals | Per-instance cached descriptor with dependency invalidation |
| PY-025 | Python internals | Metaclass that validates inherited public API collisions |
| PY-026 | Python internals | Immutable class metadata with inheritance-safe merging |
| PY-027 | Python internals | Weak observer registry safe during callback mutation |
| PY-028 | Python internals | Copy-on-write nested configuration views |
| PY-029 | Python internals | Thread-safe lazy module attribute loader |
| PY-030 | Python internals | Runtime callable signature validator |
| PY-031 | Python internals | Slots-compatible memoized property |
| PY-032 | Python internals | Identity map for weak-referenceable unhashable keys |
| PY-033 | Python internals | Nested ContextVar override manager |
| PY-034 | Algorithms | Indexed min-heap with update and delete |
| PY-035 | Algorithms | LFU cache with constant-average operations |
| PY-036 | Algorithms | Interval map merging adjacent equal-value ranges |
| PY-037 | Algorithms | Bounded-memory external merge sort |
| PY-038 | Algorithms | A* search with stale frontier handling |
| PY-039 | Algorithms | Unicode-normalized longest unique substring |
| PY-040 | Algorithms | Suffix automaton for substring queries |
| PY-041 | Algorithms | Streaming top-k with deterministic ties |
| PY-042 | Algorithms | Rollback disjoint-set union |
| PY-043 | Algorithms | Persistent segment tree for range sums |
| PY-044 | Functional programming | Map/filter/take transducers — implemented; CI pending |
| PY-045 | Functional programming | Bounded memoization with typed cache keys — implemented; CI pending |
| PY-046 | Functional programming | Retry combinator with injected clock and jitter — implemented; CI pending |
| PY-047 | Functional programming | Typed-failure short-circuit pipeline — implemented; CI pending |
| PY-048 | Functional programming | Streaming groupby for non-contiguous keys — implemented; CI pending |
| PY-049 | Functional programming | Signature-preserving function composition |
| PY-050 | Functional programming | Persistent immutable mapping |
| PY-051 | Functional programming | Debounce scheduler with fake clock |
| PY-052 | Functional programming | Lazy Cartesian product iterator |
| PY-053 | Functional programming | Dependency injection container with cycle detection |
| PY-054 | Concurrency | Fair writer-preferring read-write lock |
| PY-055 | Concurrency | Bounded thread pool with backpressure |
| PY-056 | Concurrency | Single-flight request coalescer |
| PY-057 | Concurrency | Reusable timeout-aware barrier |
| PY-058 | Concurrency | Thread-safe bounded ring buffer |
| PY-059 | Concurrency | Cancellation-safe resource pool |
| PY-060 | Concurrency | Wait-for graph deadlock detector |
| PY-061 | Concurrency | Token bucket with monotonic clock |
| PY-062 | Concurrency | Per-key-lock concurrent map |
| PY-063 | Concurrency | Deterministic work-stealing scheduler simulator |
| PY-064 | Asyncio | FIFO async semaphore with cancellation cleanup |
| PY-065 | Asyncio | Bounded async generator pipeline |
| PY-066 | Asyncio | Task supervisor with sibling cancellation |
| PY-067 | Asyncio | Async single-flight TTL cache |
| PY-068 | Asyncio | Rate-limited async client with retry budget |
| PY-069 | Asyncio | Cancellation-safe async resource manager |
| PY-070 | Asyncio | Aging async priority queue |
| PY-071 | Asyncio | Structured task group semantics |
| PY-072 | Asyncio | Ordered async merge of multiple sources |
| PY-073 | Asyncio | Async circuit breaker with half-open probes |
| PY-074 | Memory and performance | Bounded object pool and allocation study |
| PY-075 | Memory and performance | Streaming parser with record-size cap |
| PY-076 | Memory and performance | Request-scoped allocation profiler |
| PY-077 | Memory and performance | Compact trie with deletion |
| PY-078 | Memory and performance | Weighted bounded cache |
| PY-079 | Memory and performance | Zero-copy binary parser using memoryview |
| PY-080 | Memory and performance | Benchmark harness with warm-up and robust statistics |
| PY-081 | Memory and performance | Spill-to-disk buffer with cleanup |
| PY-082 | Memory and performance | Approximate distinct counter with error analysis |
| PY-083 | Memory and performance | Backpressure-aware bounded streaming pipeline |
| PY-084 | Architecture | Transactional unit of work |
| PY-085 | Architecture | Typed event bus with ordering and failure isolation |
| PY-086 | Architecture | Version-validated plugin loader |
| PY-087 | Architecture | Middleware command bus with correlation IDs |
| PY-088 | Architecture | Declarative state machine with validated transitions |
| PY-089 | Architecture | Idempotent outbox dispatcher |
| PY-090 | Architecture | Deterministic percentage feature flags |
| PY-091 | Architecture | Reproducible dependency graph planner |
| PY-092 | Architecture | Tamper-evident hash-chained audit log |
| PY-093 | Architecture | Configuration merger with provenance |
| PY-094 | Networking | Incremental HTTP header parser with size limits |
| PY-095 | Networking | Chunk-boundary-safe binary protocol decoder |
| PY-096 | Networking | DNS cache with TTL and negative caching |
| PY-097 | Networking | TCP client with explicit operation timeouts |
| PY-098 | Networking | WebSocket frame parser with fragmentation checks |
| PY-099 | Networking | Concurrent token-bucket bandwidth shaper |
| PY-100 | Networking | Connection pool with health checks |
| PY-101 | Networking | Proxy-aware safe URL validator |
| PY-102 | Networking | Deterministic network fault simulator |
| PY-103 | Networking | Bounded UDP fragment reassembly |
| PY-104 | Distributed systems | Lease manager with fencing tokens |
| PY-105 | Distributed systems | Consistent-hash ring with virtual nodes |
| PY-106 | Distributed systems | Quorum availability simulator |
| PY-107 | Distributed systems | Atomic idempotency registry with expiry |
| PY-108 | Distributed systems | Shared retry budget to prevent retry storms |
| PY-109 | Distributed systems | Deterministic event replay with deduplication |
| PY-110 | Distributed systems | Vector clock and causal comparison |
| PY-111 | Distributed systems | Gossip membership and failure detector |
| PY-112 | Distributed systems | Saga coordinator with persisted compensation |
| PY-113 | Distributed systems | Bounded broker with visibility timeout and dead letters |
| PY-114 | Databases | Transactional SQLite migration runner |
| PY-115 | Databases | Optimistic locking with version conflicts |
| PY-116 | Databases | Fork-aware validated connection pool |
| PY-117 | Databases | Stable keyset pagination helper |
| PY-118 | Databases | Write-through cache with invalidation rules |
| PY-119 | Databases | SQLite query-plan regression harness |
| PY-120 | Databases | Transactional leased job queue |
| PY-121 | Databases | SQL schema diff for constrained type system |
| PY-122 | Databases | Bounded-batch CSV importer with rollback |
| PY-123 | Databases | Repository adapter detecting N+1 query patterns |

## Publication rule

PY-024–PY-033 are currently implemented from this bank. Do not mark PY-034–PY-123 as implemented or tested until their trilingual guides, code, tests, and CI pass. The main README and [challenge catalog](README.md) count only verified completed challenges.

## Additional project lab

The next 50 project and exercise specifications are [PY-124–PY-173](PROJECT-LAB-124-173.md). They extend the existing PY-024–PY-123 exercise bank without reusing its identifiers. These entries are specifications only and do not increase the completed-challenge count.
