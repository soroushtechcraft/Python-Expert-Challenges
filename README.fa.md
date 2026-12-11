# چالش‌های تخصصی پایتون | SoroushTechCraft

این مجموعه با هدف انتشار **۳۰۰ تمرین سطح Advanced تا Research** ساخته می‌شود. هدف فقط حل مسئله یا کپی‌کردن کد نیست؛ هر تمرین باید به شما بیاموزد چگونه مسئلهٔ واقعی را تحلیل کنید، طراحی انتخاب کنید، محدودیت‌ها را بسنجید و درستی پیاده‌سازی را با تست بررسی کنید.

**زبان‌ها:** [English](README.md) · [فارسی](README.fa.md) · [Русский](README.ru.md)

## از کجا شروع کنم؟

اگر دانشجو هستید، ابتدا [راهنمای آموزشی جامع فارسی](docs/learning-guide.fa.md) را بخوانید. سپس برای هر تمرین:
1. صورت مسئله و محدودیت‌ها را بخوانید و قرارداد مورد انتظار را با زبان خود بازنویسی کنید.
2. پیش‌نیازها، فرض‌ها و ناورداها (Invariant) را مشخص کنید.
3. پیش از دیدن کد، راهکارهای جایگزین را مقایسه کنید.
4. پیاده‌سازی مرجع را بخوانید و دلیل هر تصمیم فنی را توضیح دهید.
5. تست‌ها را اجرا و دست‌کم دو تست جدید طراحی کنید.
6. پیچیدگی و محدودیت‌ها را بررسی کنید و بگویید کد چه چیزی را تضمین نمی‌کند.

**اگر مدرس هستید:** بهتر است ابتدا فقط صورت مسئله را ارائه کنید. پس از طراحی مستقل دانشجو، تحلیل و راه‌حل مرجع را برای code review به کار ببرید. راه‌حل مرجع پاسخ آماده برای رونویسی نیست؛ نمونه‌ای برای مطالعه و نقد است.

## وضعیت انتشار

**۸ تمرین از ۳۰۰ تمرین هدف‌گذاری‌شده منتشر شده‌اند.** تعداد واقعی را در [فهرست تمرین‌ها](challenges/README.md) بررسی کنید. فقط تمرین دارای صورت مسئله، پیاده‌سازی و تست منتشرشده شمرده می‌شود.

## نقشهٔ آموزشی

۱۵ حوزه و در هر حوزه ۲۰ تمرین؛ مجموع هدف‌گذاری‌شده ۳۰۰:
1. درونیات پایتون
2. شیءگرایی پیشرفته، Metaclass و Descriptor
3. برنامه‌نویسی تابعی و Decorator
4. الگوریتم‌ها و ساختارهای دادهٔ پیشرفته
5. Threading و Multiprocessing
6. Asyncio و برنامه‌نویسی رویدادمحور
7. مدیریت حافظه و بهینه‌سازی کارایی
8. الگوهای طراحی و معماری نرم‌افزار
9. شبکه و Socket Programming
10. API، سیستم‌های توزیع‌شده و Microservices
11. مهندسی و بهینه‌سازی پایگاه داده
12. مهندسی امنیت و Secure Coding
13. تست، اشکال‌زدایی و قابلیت اطمینان
14. مهندسی داده و محاسبات علمی
15. طراحی کامپایلر، مفسر و ابزارهای پایتون

## سطح‌بندی

- **Advanced:** ترکیب چند مفهوم پیشرفته با محدودیت‌های روشن.
- **Expert:** طراحی با ناورداها، مدیریت خطا، هم‌زمانی یا محدودیت منابع.
- **Master:** تصمیم‌گیری در سطح سیستم و تحلیل دقیق trade-offها.
- **Research:** مسئلهٔ باز یا تجربی با روش قابل تکرار و ارزیابی مستند.

تمرین مقدماتی در این مجموعه وجود ندارد. توزیع برنامه‌ریزی‌شدهٔ هر حوزه: ۵ Advanced، هفت Expert، پنج Master و سه Research.

## هر تمرین چه چیزی آموزش می‌دهد؟

| بخش | هدف آموزشی |
|---|---|
| صورت مسئله | تعریف ورودی، خروجی، قیود و معیار پذیرش |
| تحلیل و پیش‌نیاز | شناخت مفاهیم، فرض‌ها، ناورداها و نقاط شکست |
| راهکارهای جایگزین | مقایسهٔ طراحی‌ها و دلیل انتخاب |
| پیاده‌سازی مرجع | فهم نقش ساختار داده‌ها و ابزارها |
| تست خودکار | بررسی رفتار عادی، مرزی، خطا و هم‌زمانی |
| پیچیدگی | تحلیل زمان و حافظه با فرض‌های مشخص |
| محدودیت‌ها | شناخت مرز تضمین‌ها و فاصله تا production |

## تمرین‌های منتشرشده

### PY-001 — صف اولویت‌دار Async با جلوگیری از گرسنگی
[آموزش کامل](challenges/06-asyncio/PY-001.md) · [کد](solutions/PY_001/solution.py) · [تست‌ها](tests/test_py001.py)

موضوع‌ها: `asyncio.Condition`، صف bounded، backpressure، اولویت پویا، aging، FIFO، cancellation و shutdown تدریجی.

### PY-002 — کش Thread-Safe با TTL و Single-Flight
[آموزش کامل](challenges/07-memory-performance/PY-002.md) · [کد](solutions/PY_002/solution.py) · [تست‌ها](tests/test_py002.py)

موضوع‌ها: `RLock`، `OrderedDict`، TTL، LRU، Future، هماهنگی threadها، انتقال exception و جلوگیری از بارگذاری تکراری.

## راه‌اندازی محیط توسعه

نیازمند Python 3.11 یا جدیدتر:

```bash
python -m venv .venv
```

فعال‌سازی:
- Windows PowerShell: `.venv\\Scripts\\Activate.ps1`
- Linux/macOS: `source .venv/bin/activate`

سپس:

```bash
python -m pip install -e ".[dev]"
python -m pytest -v
ruff check .
```

- **pytest:** اجرای تست‌ها.
- **pytest-asyncio:** تست coroutineها و کد Asyncio.
- **Ruff:** بررسی سبک و برخی خطاهای قابل‌تشخیص ایستا.
- **GitHub Actions:** اجرای کنترل‌های تعریف‌شده روی نسخه‌های مختلف Python.

## اصول مهندسی

اول صحت، بعد بهینه‌سازی. ناورداها را قبل از کدنویسی مشخص کنید. فقط مسیر موفقیت را تست نکنید. تست سبز تضمین کامل production نیست. محدودیت‌های پیاده‌سازی را صریح بخوانید. کد را کپی نکنید؛ آن را بازسازی کنید و از تصمیم‌هایش دفاع کنید.

## اسناد

- [راهنمای آموزشی جامع فارسی](docs/learning-guide.fa.md)
- [سطح‌بندی دشواری](docs/difficulty-levels.md)
- [استاندارد نگارش راه‌حل](docs/solution-guidelines.md)
- [نقشهٔ راه یادگیری](docs/learning-roadmap.md)
- [راهنمای مشارکت](CONTRIBUTING.md)

مجوز پروژه MIT است؛ جزئیات در [LICENSE](LICENSE).


### PY-003 — Descriptor اعتبارسنج با پیش‌فرض مستقل
[فارسی](challenges/01-python-internals/PY-003.fa.md) · [English](challenges/01-python-internals/PY-003.en.md) · [Русский](challenges/01-python-internals/PY-003.ru.md) · [کد](solutions/PY_003/solution.py) · [تست](tests/test_py003.py)

### PY-004 — مرتب‌سازی توپولوژیک پایدار
[فارسی](challenges/04-algorithms/PY-004.fa.md) · [English](challenges/04-algorithms/PY-004.en.md) · [Русский](challenges/04-algorithms/PY-004.ru.md) · [کد](solutions/PY_004/solution.py) · [تست](tests/test_py004.py)

### PY-005 — زمان‌بندی Retry نمایی خالص با Jitter
[فارسی](challenges/03-functional/PY-005.fa.md) · [English](challenges/03-functional/PY-005.en.md) · [Русский](challenges/03-functional/PY-005.ru.md) · [کد](solutions/PY_005/solution.py) · [تست](tests/test_py005.py)

### PY-006 — سلول نتیجهٔ یک‌بارانتشار هم‌زمان
[فارسی](challenges/05-concurrency/PY-006.fa.md) · [English](challenges/05-concurrency/PY-006.en.md) · [Русский](challenges/05-concurrency/PY-006.ru.md) · [کد](solutions/PY_006/solution.py) · [تست](tests/test_py006.py)

### PY-007 — Decoder جریانی JSON Lines با حافظهٔ محدود
[فارسی](challenges/14-data-science/PY-007.fa.md) · [English](challenges/14-data-science/PY-007.en.md) · [Русский](challenges/14-data-science/PY-007.ru.md) · [کد](solutions/PY_007/solution.py) · [تست](tests/test_py007.py)

### PY-008 — Decoder جریانی فریم‌های باینری با طول پیشوندی
[فارسی](challenges/09-networking/PY-008.fa.md) · [English](challenges/09-networking/PY-008.en.md) · [Русский](challenges/09-networking/PY-008.ru.md) · [کد](solutions/PY_008/solution.py) · [تست](tests/test_py008.py)
