# Python Expert Challenges | SoroushTechCraft

Инженерная учебная программа по Python с целью подготовить **300 задач уровня Advanced–Research**. Цель — не копирование кода, а развитие навыков анализа ограничений, определения инвариантов, сравнения решений, реализации и проверки корректности тестами.

**Языки:** [English](README.md) · [فارسی](README.fa.md) · [Русский](README.ru.md)

## Как изучать репозиторий

Начните с [подробного учебного руководства на персидском языке](docs/learning-guide.fa.md). Для каждой задачи:

1. Прочитайте условие и ограничения, сформулируйте контракт.
2. Определите необходимые знания, допущения и инварианты.
3. Сравните альтернативные подходы до чтения эталонного кода.
4. Изучите реализацию и объясните назначение важных решений.
5. Запустите тесты и добавьте минимум два собственных теста.
6. Проанализируйте сложность и эксплуатационные ограничения.

Преподаватель может сначала предоставить только условие, а затем использовать эталон для разбора кода. Решение предназначено для изучения и критики, а не для слепого копирования.

## Статус публикации

**Опубликованы 8 из 300 запланированных задач.** Фактическое состояние указано в [каталоге задач](challenges/README.md). Задача считается опубликованной только при наличии условия, реализации и тестов.

## Учебная программа

15 направлений по 20 задач:
1. Внутреннее устройство Python
2. ООП, метаклассы и дескрипторы
3. Функциональное программирование и декораторы
4. Алгоритмы и продвинутые структуры данных
5. Потоки и процессы
6. Asyncio и событийная архитектура
7. Память и производительность
8. Паттерны проектирования и архитектура ПО
9. Сети и сокеты
10. API и распределённые системы
11. Проектирование и оптимизация баз данных
12. Безопасность и secure coding
13. Тестирование и надёжность
14. Инженерия данных и научные вычисления
15. Компиляторы, интерпретаторы и инструменты Python

## Уровни сложности

- **Advanced:** продвинутые концепции и явные ограничения.
- **Expert:** инварианты, обработка ошибок, конкурентность или управление ресурсами.
- **Master:** системное проектирование и анализ компромиссов.
- **Research:** открытая или экспериментальная задача с воспроизводимой методикой.

Задачи для начинающих исключены. План на каждое направление: 5 Advanced, 7 Expert, 5 Master и 3 Research.

## Что включает каждая задача

Точное условие и критерии приёмки; необходимые знания, допущения и инварианты; альтернативные решения с компромиссами; полная эталонная реализация; автоматические тесты; анализ времени и памяти; эксплуатационные ограничения.

## Опубликованные задачи

- [PY-001 — Bounded Async Priority Queue with Starvation Resistance](challenges/06-asyncio/PY-001.md): [решение](solutions/PY_001/solution.py) · [тесты](tests/test_py001.py)
- [PY-002 — Thread-Safe TTL Cache with Single-Flight Loading](challenges/07-memory-performance/PY-002.md): [решение](solutions/PY_002/solution.py) · [тесты](tests/test_py002.py)

Подробные учебные разборы находятся на страницах задач и в [персидском учебном руководстве](docs/learning-guide.fa.md).

## Настройка окружения

Требуется Python 3.11+:

```bash
python -m venv .venv
# Windows PowerShell: .venv\\Scripts\\Activate.ps1
# Linux/macOS: source .venv/bin/activate
python -m pip install -e ".[dev]"
python -m pytest -v
ruff check .
```

pytest запускает тесты; pytest-asyncio поддерживает coroutine-тесты; Ruff проверяет стиль и отдельные статические ошибки; GitHub Actions выполняет проверки на настроенных версиях Python.

## Инженерные принципы

Сначала корректность, затем оптимизация. Определяйте инварианты до кода. Проверяйте ошибки и граничные случаи. Успешные тесты подтверждают покрытые сценарии, но не гарантируют универсальную готовность к production. Всегда изучайте ограничения.

См. [уровни сложности](docs/difficulty-levels.md), [стандарт решений](docs/solution-guidelines.md), [план обучения](docs/learning-roadmap.md) и [участие в проекте](CONTRIBUTING.md).

Лицензия MIT.


### PY-003 — Validated Descriptor with Per-Instance Defaults
[Русский](challenges/01-python-internals/PY-003.ru.md) · [English](challenges/01-python-internals/PY-003.en.md) · [فارسی](challenges/01-python-internals/PY-003.fa.md) · [код](solutions/PY_003/solution.py) · [тесты](tests/test_py003.py)

### PY-004 — Deterministic Stable Topological Ordering
[Русский](challenges/04-algorithms/PY-004.ru.md) · [English](challenges/04-algorithms/PY-004.en.md) · [فارسی](challenges/04-algorithms/PY-004.fa.md) · [код](solutions/PY_004/solution.py) · [тесты](tests/test_py004.py)

### PY-005 — Pure Exponential Retry Schedule with Bounded Jitter
[Русский](challenges/03-functional/PY-005.ru.md) · [English](challenges/03-functional/PY-005.en.md) · [فارسی](challenges/03-functional/PY-005.fa.md) · [код](solutions/PY_005/solution.py) · [тесты](tests/test_py005.py)

### PY-006 — Linearizable One-Shot Result Cell
[Русский](challenges/05-concurrency/PY-006.ru.md) · [English](challenges/05-concurrency/PY-006.en.md) · [فارسی](challenges/05-concurrency/PY-006.fa.md) · [код](solutions/PY_006/solution.py) · [тесты](tests/test_py006.py)

### PY-007 — Bounded-Memory Streaming JSON Lines Decoder
[Русский](challenges/14-data-science/PY-007.ru.md) · [English](challenges/14-data-science/PY-007.en.md) · [فارسی](challenges/14-data-science/PY-007.fa.md) · [код](solutions/PY_007/solution.py) · [тесты](tests/test_py007.py)

### PY-008 — Bounded-Memory Length-Prefixed Binary Frame Decoder
[Русский](challenges/09-networking/PY-008.ru.md) · [English](challenges/09-networking/PY-008.en.md) · [فارسی](challenges/09-networking/PY-008.fa.md) · [код](solutions/PY_008/solution.py) · [тесты](tests/test_py008.py)
