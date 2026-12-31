# Python Expert Challenges | SoroushTechCraft

![SoroushTechCraft](https://img.shields.io/badge/SOROUSH%20TECH%20CRAFT-Black%20%2F%20Emerald-00E676?style=for-the-badge&labelColor=111111) ![Curriculum](https://img.shields.io/badge/Python%20Challenges-Advanced%20%E2%86%92%20Research-00C853?style=for-the-badge&labelColor=111111)

Этот репозиторий постепенно станет подборкой из 300 сложных задач по Python — от уровня Advanced до исследовательских проектов. Для каждой опубликованной задачи доступны чёткое условие, эталонная реализация и тесты. По ним можно проверить собственный вариант и разобраться, почему было выбрано именно такое решение.

Здесь важно не просто добиться успешного прохождения тестов. Гораздо полезнее понять инженерные решения, их ограничения и ситуации, в которых выбранный подход может оказаться неудачным.

**Языки:** [English](README.md) · [فارسی](README.fa.md) · [Русский](README.ru.md)

## Состояние репозитория

| Показатель | Текущее значение |
|---|---:|
| Задачи с тремя руководствами, кодом и тестами (CI новой серии ожидается) | **43** |
| Новые реализации с успешными pytest-тестами, финальная проверка Ruff ожидается (PY-034–PY-043) | **10** |
| Успешные тесты в последнем запуске pytest | **209** |
| Дополнительные условия задач (PY-024–PY-123) | **100** |
| Новые спецификации проектов и задач (PY-124–PY-173) | **50** |
| Целевой объём учебной программы | **300** |

[Лаборатория проектов](challenges/PROJECT-LAB-124-173.md) содержит 50 новых спецификаций по алгоритмам, архитектуре ПО, конкурентности, сетям, базам данных, защитной безопасности, тестированию, данным и машинному обучению, инструментам компиляторов и комплексным проектам. Пока это постановки задач и критерии приёмки, а не готовые реализации; поэтому они не увеличивают число завершённых задач.

## С чего начать

Если вы впервые открыли репозиторий, начните с [учебного руководства на персидском языке](docs/learning-guide.fa.md). Для каждой задачи рекомендую такой порядок:

1. Прочитайте условие и сформулируйте гарантии, которые должна обеспечивать функция или компонент.
2. До просмотра решения определите допущения, граничные случаи и инварианты.
3. Продумайте хотя бы один альтернативный вариант и выясните, в каких условиях он даст сбой.
4. Напишите собственную реализацию, а затем сравните её с эталоном.
5. Запустите тесты и добавьте проверки для вопросов, которые у вас остались.
6. Оцените сложность и ограничения, важные не только в тестовой среде.

Преподаватель может сначала выдать студентам только условие, а эталонный код оставить для последующего разбора.

## Статус публикации

**Полностью опубликовано 33 из 300 запланированных задач.** Задача учитывается в этом числе только тогда, когда в репозитории есть условие, реализация и тесты. Актуальное количество указано в [каталоге задач](challenges/README.md). Последний полный запуск pytest завершился результатом **209 passed**. Затем Ruff обнаружил одну проблему с форматированием импортов в `solutions/PY_047/solution.py`; она исправлена в коммите `cf1fed7`. Новый запуск CI после этого исправления пока не обнаружен.

## Учебная программа

План охватывает 15 направлений, по 20 задач в каждом:

1. Внутреннее устройство Python
2. ООП, метаклассы и дескрипторы
3. Функциональное программирование и декораторы
4. Алгоритмы и продвинутые структуры данных
5. Конкурентность, потоки и процессы
6. Asyncio и событийная архитектура
7. Управление памятью и производительность
8. Шаблоны проектирования и архитектура ПО
9. Сети и Socket Programming
10. API и распределённые системы
11. Проектирование и оптимизация баз данных
12. Безопасность и Secure Coding
13. Тестирование, отладка и надёжность
14. Инженерия данных и научные вычисления
15. Компиляторы, интерпретаторы и инструменты Python

## Уровни сложности

- **Advanced:** несколько продвинутых концепций при явно заданных ограничениях.
- **Expert:** корректность зависит от инвариантов, обработки ошибок, конкурентности или управления ресурсами.
- **Master:** проектирование на уровне системы и анализ последствий выбранных решений.
- **Research:** открытая или экспериментальная задача с воспроизводимой методикой.

Задачи для начинающих не входят в эту подборку. Для каждого направления запланировано 5 задач Advanced, 7 Expert, 5 Master и 3 Research.

## Опубликованные задачи

| ID | Тема | Материалы |
|---|---|---|
| PY-001 | Асинхронная очередь приоритетов с защитой от голодания | [Условие и разбор](challenges/06-asyncio/PY-001.md) · [Код](solutions/PY_001/solution.py) · [Тесты](tests/test_py001.py) |
| PY-002 | Потокобезопасный TTL-кэш с Single-Flight | [Условие и разбор](challenges/07-memory-performance/PY-002.md) · [Код](solutions/PY_002/solution.py) · [Тесты](tests/test_py002.py) |
| PY-003 | Проверяемый descriptor с отдельными значениями по умолчанию | [RU](challenges/01-python-internals/PY-003.ru.md) · [EN](challenges/01-python-internals/PY-003.en.md) · [FA](challenges/01-python-internals/PY-003.fa.md) · [Код](solutions/PY_003/solution.py) · [Тесты](tests/test_py003.py) |
| PY-004 | Стабильная детерминированная топологическая сортировка | [RU](challenges/04-algorithms/PY-004.ru.md) · [EN](challenges/04-algorithms/PY-004.en.md) · [FA](challenges/04-algorithms/PY-004.fa.md) · [Код](solutions/PY_004/solution.py) · [Тесты](tests/test_py004.py) |
| PY-005 | Чистая экспоненциальная стратегия повторов с ограниченным jitter | [RU](challenges/03-functional/PY-005.ru.md) · [EN](challenges/03-functional/PY-005.en.md) · [FA](challenges/03-functional/PY-005.fa.md) · [Код](solutions/PY_005/solution.py) · [Тесты](tests/test_py005.py) |
| PY-006 | Линеаризуемая ячейка однократной публикации результата | [RU](challenges/05-concurrency/PY-006.ru.md) · [EN](challenges/05-concurrency/PY-006.en.md) · [FA](challenges/05-concurrency/PY-006.fa.md) · [Код](solutions/PY_006/solution.py) · [Тесты](tests/test_py006.py) |
| PY-007 | Потоковый декодер JSON Lines с ограниченной памятью | [RU](challenges/14-data-science/PY-007.ru.md) · [EN](challenges/14-data-science/PY-007.en.md) · [FA](challenges/14-data-science/PY-007.fa.md) · [Код](solutions/PY_007/solution.py) · [Тесты](tests/test_py007.py) |
| PY-008 | Декодер бинарных кадров с префиксом длины | [RU](challenges/09-networking/PY-008.ru.md) · [EN](challenges/09-networking/PY-008.en.md) · [FA](challenges/09-networking/PY-008.fa.md) · [Код](solutions/PY_008/solution.py) · [Тесты](tests/test_py008.py) |
| PY-009 | Проверяемые дескрипторы с безопасным наследованием | [RU](challenges/02-oop/PY-009.ru.md) · [EN](challenges/02-oop/PY-009.en.md) · [FA](challenges/02-oop/PY-009.fa.md) · [Код](solutions/PY_009/solution.py) · [Тесты](tests/test_py009.py) |
| PY-010 | Потокобезопасный внутрипроцессный Outbox | [RU](challenges/08-design-patterns/PY-010.ru.md) · [EN](challenges/08-design-patterns/PY-010.en.md) · [FA](challenges/08-design-patterns/PY-010.fa.md) · [Код](solutions/PY_010/solution.py) · [Тесты](tests/test_py010.py) |
| PY-011 | Оптимистическое управление конкурентностью в SQLite | [RU](challenges/11-databases/PY-011.ru.md) · [EN](challenges/11-databases/PY-011.en.md) · [FA](challenges/11-databases/PY-011.fa.md) · [Код](solutions/PY_011/solution.py) · [Тесты](tests/test_py011.py) |
| PY-012 | Межплатформенная защита от Path Traversal в архивах | [RU](challenges/12-security/PY-012.ru.md) · [EN](challenges/12-security/PY-012.en.md) · [FA](challenges/12-security/PY-012.fa.md) · [Код](solutions/PY_012/solution.py) · [Тесты](tests/test_py012.py) |
| PY-013 | Детерминированное внедрение отказов для тестирования восстановления | [RU](challenges/13-testing/PY-013.ru.md) · [EN](challenges/13-testing/PY-013.en.md) · [FA](challenges/13-testing/PY-013.fa.md) · [Код](solutions/PY_013/solution.py) · [Тесты](tests/test_py013.py) |
| PY-014 | Ограниченный реестр ключей идемпотентности с атомарным захватом | [RU](challenges/10-distributed-systems/PY-014.ru.md) · [EN](challenges/10-distributed-systems/PY-014.en.md) · [FA](challenges/10-distributed-systems/PY-014.fa.md) · [Код](solutions/PY_014/solution.py) · [Тесты](tests/test_py014.py) |
| PY-015 | Парсер Pratt с явным приоритетом и позициями в исходном тексте | [RU](challenges/15-compiler-tooling/PY-015.ru.md) · [EN](challenges/15-compiler-tooling/PY-015.en.md) · [FA](challenges/15-compiler-tooling/PY-015.fa.md) · [Код](solutions/PY_015/solution.py) · [Тесты](tests/test_py015.py) |
| PY-016 | Поточная оценка квантиля алгоритмом P² | [RU](challenges/14-data-science/PY-016.ru.md) · [EN](challenges/14-data-science/PY-016.en.md) · [FA](challenges/14-data-science/PY-016.fa.md) · [Код](solutions/PY_016/solution.py) · [Тесты](tests/test_py016.py) |
| PY-017 | Слабая карта идентичности с защитой от ABA | [RU](challenges/01-python-internals/PY-017.ru.md) · [EN](challenges/01-python-internals/PY-017.en.md) · [FA](challenges/01-python-internals/PY-017.fa.md) · [Код](solutions/PY_017/solution.py) · [Тесты](tests/test_py017.py) |
| PY-018 | Граф зависимостей дескрипторов с обнаружением циклов | [RU](challenges/02-oop/PY-018.ru.md) · [EN](challenges/02-oop/PY-018.en.md) · [FA](challenges/02-oop/PY-018.fa.md) · [Код](solutions/PY_018/solution.py) · [Тесты](tests/test_py018.py) |
| PY-019 | Стабильное K-way слияние отсортированных потоков | [RU](challenges/04-algorithms/PY-019.ru.md) · [EN](challenges/04-algorithms/PY-019.en.md) · [FA](challenges/04-algorithms/PY-019.fa.md) · [Код](solutions/PY_019/solution.py) · [Тесты](tests/test_py019.py) |
| PY-020 | Ограниченный Async Map с сохранением порядка | [RU](challenges/06-asyncio/PY-020.ru.md) · [EN](challenges/06-asyncio/PY-020.en.md) · [FA](challenges/06-asyncio/PY-020.fa.md) · [Код](solutions/PY_020/solution.py) · [Тесты](tests/test_py020.py) |
| PY-021 | Ограничение путей с учётом символических ссылок | [RU](challenges/12-security/PY-021.ru.md) · [EN](challenges/12-security/PY-021.en.md) · [FA](challenges/12-security/PY-021.fa.md) · [Код](solutions/PY_021/solution.py) · [Тесты](tests/test_py021.py) |
| PY-022 | Транзакционная очередь аренды задач SQLite | [RU](challenges/11-databases/PY-022.ru.md) · [EN](challenges/11-databases/PY-022.en.md) · [FA](challenges/11-databases/PY-022.fa.md) · [Код](solutions/PY_022/solution.py) · [Тесты](tests/test_py022.py) |
| PY-023 | Детерминированный автомат Circuit Breaker | [RU](challenges/13-testing/PY-023.ru.md) · [EN](challenges/13-testing/PY-023.en.md) · [FA](challenges/13-testing/PY-023.fa.md) · [Код](solutions/PY_023/solution.py) · [Тесты](tests/test_py023.py) |
| PY-024 | Кэшируемый дескриптор с инвалидацией для каждого экземпляра | [RU](challenges/01-python-internals/PY-024.ru.md) · [EN](challenges/01-python-internals/PY-024.en.md) · [FA](challenges/01-python-internals/PY-024.fa.md) · [Код](solutions/PY_024/solution.py) · [Тесты](tests/test_py024.py) |
| PY-025 | Метакласс для проверки конфликтов публичного API при наследовании | [RU](challenges/02-oop/PY-025.ru.md) · [EN](challenges/02-oop/PY-025.en.md) · [FA](challenges/02-oop/PY-025.fa.md) · [Код](solutions/PY_025/solution.py) · [Тесты](tests/test_py025.py) |
| PY-026 | Неизменяемые метаданные класса с безопасным слиянием | [RU](challenges/01-python-internals/PY-026.ru.md) · [EN](challenges/01-python-internals/PY-026.en.md) · [FA](challenges/01-python-internals/PY-026.fa.md) · [Код](solutions/PY_026/solution.py) · [Тесты](tests/test_py026.py) |
| PY-027–PY-030 | Слабые наблюдатели, Copy-on-Write конфигурация, потокобезопасная ленивая загрузка и проверка сигнатур | [RU](challenges/01-python-internals/PY-027-030.ru.md) · [EN](challenges/01-python-internals/PY-027-030.en.md) · [FA](challenges/01-python-internals/PY-027-030.fa.md) · [Код](solutions/advanced_bank.py) · [Тесты](tests/test_advanced_bank.py) |
| PY-031 | Мемоизированное свойство, совместимое с __slots__ | [RU](challenges/01-python-internals/PY-031.ru.md) · [EN](challenges/01-python-internals/PY-031.en.md) · [FA](challenges/01-python-internals/PY-031.fa.md) · [Код](solutions/PY_031/solution.py) · [Тесты](tests/test_py031.py) |
| PY-032 | Потокобезопасная слабая карта идентичности для нехешируемых ключей | [RU](challenges/01-python-internals/PY-032.ru.md) · [EN](challenges/01-python-internals/PY-032.en.md) · [FA](challenges/01-python-internals/PY-032.fa.md) · [Код](solutions/PY_032/solution.py) · [Тесты](tests/test_py032.py) |
| PY-033 | Вложенные контекстные настройки с ContextVar | [RU](challenges/01-python-internals/PY-033.ru.md) · [EN](challenges/01-python-internals/PY-033.en.md) · [FA](challenges/01-python-internals/PY-033.fa.md) · [Код](solutions/PY_033/solution.py) · [Тесты](tests/test_py033.py) |
| PY-034 | Индексируемая min-куча с обновлением ключа за O(log n) | [RU](challenges/04-algorithms/PY-034-043.ru.md) · [EN](challenges/04-algorithms/PY-034-043.en.md) · [FA](challenges/04-algorithms/PY-034-043.fa.md) · [Код](solutions/py034_043.py) · [Тесты](tests/test_py034_043.py) · CI ожидается |
| PY-035 | LFU-кэш с вытеснением наименее часто используемых элементов | [RU](challenges/04-algorithms/PY-034-043.ru.md) · [EN](challenges/04-algorithms/PY-034-043.en.md) · [FA](challenges/04-algorithms/PY-034-043.fa.md) · [Код](solutions/py034_043.py) · [Тесты](tests/test_py034_043.py) · CI ожидается |
| PY-036 | Карта интервалов с присваиванием диапазонов | [RU](challenges/04-algorithms/PY-034-043.ru.md) · [EN](challenges/04-algorithms/PY-034-043.en.md) · [FA](challenges/04-algorithms/PY-034-043.fa.md) · [Код](solutions/py034_043.py) · [Тесты](tests/test_py034_043.py) · CI ожидается |
| PY-037 | Внешняя сортировка слиянием | [RU](challenges/04-algorithms/PY-034-043.ru.md) · [EN](challenges/04-algorithms/PY-034-043.en.md) · [FA](challenges/04-algorithms/PY-034-043.fa.md) · [Код](solutions/py034_043.py) · [Тесты](tests/test_py034_043.py) · CI ожидается |
| PY-038 | Поиск кратчайшего пути алгоритмом A* | [RU](challenges/04-algorithms/PY-034-043.ru.md) · [EN](challenges/04-algorithms/PY-034-043.en.md) · [FA](challenges/04-algorithms/PY-034-043.fa.md) · [Код](solutions/py034_043.py) · [Тесты](tests/test_py034_043.py) · CI ожидается |
| PY-039 | Самая длинная подстрока без повторяющихся символов | [RU](challenges/04-algorithms/PY-034-043.ru.md) · [EN](challenges/04-algorithms/PY-034-043.en.md) · [FA](challenges/04-algorithms/PY-034-043.fa.md) · [Код](solutions/py034_043.py) · [Тесты](tests/test_py034_043.py) · CI ожидается |
| PY-040 | Суффиксный автомат | [RU](challenges/04-algorithms/PY-034-043.ru.md) · [EN](challenges/04-algorithms/PY-034-043.en.md) · [FA](challenges/04-algorithms/PY-034-043.fa.md) · [Код](solutions/py034_043.py) · [Тесты](tests/test_py034_043.py) · CI ожидается |
| PY-041 | Потоковое вычисление Top-K | [RU](challenges/04-algorithms/PY-034-043.ru.md) · [EN](challenges/04-algorithms/PY-034-043.en.md) · [FA](challenges/04-algorithms/PY-034-043.fa.md) · [Код](solutions/py034_043.py) · [Тесты](tests/test_py034_043.py) · CI ожидается |
| PY-042 | DSU с откатом операций (Rollback DSU) | [RU](challenges/04-algorithms/PY-034-043.ru.md) · [EN](challenges/04-algorithms/PY-034-043.en.md) · [FA](challenges/04-algorithms/PY-034-043.fa.md) · [Код](solutions/py034_043.py) · [Тесты](tests/test_py034_043.py) · CI ожидается |
| PY-043 | Персистентное дерево отрезков | [RU](challenges/04-algorithms/PY-034-043.ru.md) · [EN](challenges/04-algorithms/PY-034-043.en.md) · [FA](challenges/04-algorithms/PY-034-043.fa.md) · [Код](solutions/py034_043.py) · [Тесты](tests/test_py034_043.py) · CI ожидается |

## Настройка окружения

Рекомендуется Python 3.11 или новее.

```bash
python -m venv .venv
# Windows PowerShell: .venv\\Scripts\\Activate.ps1
# Linux/macOS: source .venv/bin/activate
python -m pip install -e ".[dev]"
python -m pytest -v
ruff check .
```

pytest запускает тесты, pytest-asyncio используется для coroutine-тестов, а Ruff проверяет стиль и некоторые статические ошибки. GitHub Actions выполняет настроенные проверки на поддерживаемых версиях Python.

## Инженерный подход

Сначала добиваемся корректности, затем думаем об оптимизации. Проверяйте не только обычные входные данные, но и границы, ошибки и необычные сценарии. Успешные тесты подтверждают только те случаи, для которых написаны проверки; они не доказывают готовность к любой production-среде. Ограничения реализации нужно описывать прямо.

## Дополнительные материалы

- [Учебное руководство (персидский)](docs/learning-guide.fa.md)
- [Уровни сложности](docs/difficulty-levels.md)
- [Рекомендации по оформлению решений](docs/solution-guidelines.md)
- [План обучения](docs/learning-roadmap.md)
- [Участие в проекте](CONTRIBUTING.md)

Лицензия MIT.


## Банк из 100 новых задач

100 постановок PY-024–PY-123 собраны в [банке из 100 задач](challenges/EXERCISE-BANK-100.md). Оставшиеся задачи не входят в число завершённых, пока для них не будут добавлены руководства на трёх языках, код, тесты и успешный CI.

## Новая лаборатория проектов (PY-124–PY-173)

[Открыть 50 новых спецификаций проектов и задач](challenges/PROJECT-LAB-124-173.md). Сейчас это условия и критерии приёмки, а не готовые реализации; они не включаются в число завершённых задач до добавления эталонного кода, тестов и проверки CI.


## Задачи по функциональному программированию (PY-044–PY-048)

- [PY-044 — Композиционные трансдьюсеры Map/Filter/Take](challenges/03-functional/PY-044.ru.md) · [EN](challenges/03-functional/PY-044.en.md) · [FA](challenges/03-functional/PY-044.fa.md) · [Код](solutions/PY_044/solution.py) · [Тесты](tests/test_py044.py)
- [PY-045 — Ограниченное мемоизирование с типизированными ключами](challenges/03-functional/PY-045.ru.md) · [EN](challenges/03-functional/PY-045.en.md) · [FA](challenges/03-functional/PY-045.fa.md) · [Код](solutions/PY_045/solution.py) · [Тесты](tests/test_py045.py)
- [PY-046 — Комбинатор повторов с внедрёнными часами и джиттером](challenges/03-functional/PY-046.ru.md) · [EN](challenges/03-functional/PY-046.en.md) · [FA](challenges/03-functional/PY-046.fa.md) · [Код](solutions/PY_046/solution.py) · [Тесты](tests/test_py046.py)
- [PY-047 — Конвейер с коротким замыканием и типизированной ошибкой](challenges/03-functional/PY-047.ru.md) · [EN](challenges/03-functional/PY-047.en.md) · [FA](challenges/03-functional/PY-047.fa.md) · [Код](solutions/PY_047/solution.py) · [Тесты](tests/test_py047.py)
- [PY-048 — Потоковая группировка непоследовательных ключей](challenges/03-functional/PY-048.ru.md) · [EN](challenges/03-functional/PY-048.en.md) · [FA](challenges/03-functional/PY-048.fa.md) · [Код](solutions/PY_048/solution.py) · [Тесты](tests/test_py048.py)


## PY-059–PY-063 — Инженерия конкурентности

- [PY-059 — Асинхронный пул ресурсов с безопасной отменой](challenges/05-concurrency/PY-059.ru.md) · [EN](challenges/05-concurrency/PY-059.en.md) · [FA](challenges/05-concurrency/PY-059.fa.md) · [RU](challenges/05-concurrency/PY-059.ru.md) · [Code](solutions/py059_063.py) · [Tests](tests/test_py059_063.py) — Expert
- [PY-060 — Детектор взаимоблокировок по графу ожидания](challenges/05-concurrency/PY-060.ru.md) · [EN](challenges/05-concurrency/PY-060.en.md) · [FA](challenges/05-concurrency/PY-060.fa.md) · [RU](challenges/05-concurrency/PY-060.ru.md) · [Code](solutions/py059_063.py) · [Tests](tests/test_py059_063.py) — Research
- [PY-061 — Token Bucket с внедряемыми монотонными часами](challenges/05-concurrency/PY-061.ru.md) · [EN](challenges/05-concurrency/PY-061.en.md) · [FA](challenges/05-concurrency/PY-061.fa.md) · [RU](challenges/05-concurrency/PY-061.ru.md) · [Code](solutions/py059_063.py) · [Tests](tests/test_py059_063.py) — Advanced
- [PY-062 — Карта блокировок по ключам с безопасным удалением](challenges/05-concurrency/PY-062.ru.md) · [EN](challenges/05-concurrency/PY-062.en.md) · [FA](challenges/05-concurrency/PY-062.fa.md) · [RU](challenges/05-concurrency/PY-062.ru.md) · [Code](solutions/py059_063.py) · [Tests](tests/test_py059_063.py) — Master
- [PY-063 — Детерминированный симулятор планировщика Work-Stealing](challenges/05-concurrency/PY-063.ru.md) · [EN](challenges/05-concurrency/PY-063.en.md) · [FA](challenges/05-concurrency/PY-063.fa.md) · [RU](challenges/05-concurrency/PY-063.ru.md) · [Code](solutions/py059_063.py) · [Tests](tests/test_py059_063.py) — Research

Закоммичено руководств, реализаций и тестов: **43 из 300**. CI проверяется отдельно.
