# چالش‌های تخصصی پایتون | SoroushTechCraft

![SoroushTechCraft](https://img.shields.io/badge/SOROUSH%20TECH%20CRAFT-Black%20%2F%20Emerald-00E676?style=for-the-badge&labelColor=111111) ![Curriculum](https://img.shields.io/badge/Python%20Challenges-Advanced%20%E2%86%92%20Research-00C853?style=for-the-badge&labelColor=111111)

این مخزن قرار است به‌مرور به مجموعه‌ای از ۳۰۰ تمرین جدی پایتون تبدیل شود؛ از سطح Advanced تا مسئله‌های پژوهش‌محور. هر تمرینِ منتشرشده باید صورت مسئله روشن، کد مرجع و تست داشته باشد تا بتوانید هم راه‌حل خودتان را بسنجید و هم دربارهٔ تصمیم‌های فنی آن بحث کنید.

اینجا قرار نیست فقط کد را اجرا کنید و از سبزشدن تست‌ها عبور کنید. مهم‌تر این است که بفهمید چرا یک طراحی انتخاب شده و در چه شرایطی ممکن است جواب ندهد.

**زبان‌ها:** [English](README.md) · [فارسی](README.fa.md) · [Русский](README.ru.md)

## نمای کلی مخزن

| شاخص | وضعیت فعلی |
|---|---:|
| تمرین‌های دارای راهنمای سه‌زبانه، کد و تست (CI دسته جدید در انتظار) | **۴۳** |
| پیاده‌سازی‌های جدید با تست موفق و بررسی نهایی Ruff در انتظار (PY-034 تا PY-043) | **۱۰** |
| تعداد تست‌های موفق در آخرین اجرای pytest | **۲۰۹** |
| صورت‌مسئله‌های بانک تمرین (PY-024 تا PY-123) | **۱۰۰** |
| مشخصات جدید پروژه و تمرین (PY-124 تا PY-173) | **۵۰** |
| هدف نهایی برنامهٔ آموزشی | **۳۰۰** |

[آزمایشگاه پروژه‌ها](challenges/PROJECT-LAB-124-173.md) شامل ۵۰ مشخصات تازه در حوزه‌های الگوریتم، معماری نرم‌افزار، هم‌زمانی، شبکه، پایگاه داده، امنیت دفاعی، آزمون نرم‌افزار، داده و یادگیری ماشین، ابزارهای کامپایلر و پروژه‌های جامع است. این موارد فعلاً صورت‌مسئله و معیار پذیرش هستند، نه پیاده‌سازی تکمیل‌شده؛ بنابراین به تعداد تمرین‌های تکمیل‌شده اضافه نمی‌شوند.

## از کجا شروع کنید؟

اگر اولین بار است که به مخزن سر می‌زنید، از [راهنمای آموزشی فارسی](docs/learning-guide.fa.md) شروع کنید. برای هر تمرین این مسیر را پیشنهاد می‌کنم:

1. صورت مسئله را بخوانید و دقیق بنویسید که تابع یا مؤلفه باید چه رفتاری را تضمین کند.
2. پیش از دیدن راه‌حل، فرض‌ها، حالت‌های مرزی و ناورداها را مشخص کنید.
3. دست‌کم یک طراحی جایگزین در نظر بگیرید و ببینید کجا ممکن است به مشکل بخورد.
4. پیاده‌سازی خودتان را انجام دهید و بعد آن را با کد مرجع مقایسه کنید.
5. تست‌ها را اجرا کنید و برای ابهام‌هایی که هنوز دارید، تست تازه بنویسید.
6. پیچیدگی و محدودیت‌هایی را بررسی کنید که بیرون از محیط تست هم اهمیت دارند.

اگر مدرس هستید، می‌توانید ابتدا فقط صورت مسئله را در اختیار دانشجو بگذارید و کد مرجع را برای جلسهٔ بررسی و نقد نگه دارید.

## وضعیت انتشار

**۴۳ تمرین از ۳۰۰ تمرین برنامه‌ریزی‌شده دارای راهنمای سه‌زبانه، پیاده‌سازی و تست هستند؛ نتیجه CI دسته جدید در انتظار است.** یک تمرین زمانی در آمار انتشار حساب می‌شود که صورت مسئله، پیاده‌سازی و تست آن هر سه در مخزن موجود باشند. [فهرست تمرین‌ها](challenges/README.md) مرجع تعداد منتشرشده است. آخرین اجرای کامل pytest شامل **۲۰۹ تست موفق** بوده است. پس از اجرای تست‌ها، Ruff یک ایراد فاصله‌گذاری Import در `solutions/PY_047/solution.py` گزارش کرد که در Commit `cf1fed7` اصلاح شد؛ اجرای تازه CI برای این اصلاح هنوز مشاهده نشده است.

## سرفصل‌ها

برنامه شامل ۱۵ حوزه است و برای هر حوزه ۲۰ تمرین در نظر گرفته شده:

1. درونیات پایتون
2. شیءگرایی، Metaclass و Descriptor
3. برنامه‌نویسی تابعی و Decorator
4. الگوریتم‌ها و ساختارهای دادهٔ پیشرفته
5. هم‌زمانی، Threading و Multiprocessing
6. Asyncio و برنامه‌نویسی رویدادمحور
7. مدیریت حافظه و کارایی
8. الگوهای طراحی و معماری نرم‌افزار
9. شبکه و Socket Programming
10. API و سیستم‌های توزیع‌شده
11. مهندسی و بهینه‌سازی پایگاه داده
12. مهندسی امنیت و Secure Coding
13. تست، اشکال‌زدایی و قابلیت اطمینان
14. مهندسی داده و محاسبات علمی
15. طراحی کامپایلر، مفسر و ابزارهای پایتون

## سطح دشواری

- **Advanced:** ترکیب چند مفهوم پیشرفته در کنار محدودیت‌های مشخص.
- **Expert:** مسائلی که درستی آن‌ها به ناورداها، مدیریت خطا، هم‌زمانی یا منابع وابسته است.
- **Master:** طراحی در سطح سیستم و بررسی دقیق هزینه و فایدهٔ انتخاب‌ها.
- **Research:** مسئله‌ای باز یا تجربی که روش بررسی آن باید قابل تکرار باشد.

تمرین مقدماتی در این مجموعه قرار نمی‌گیرد. ترکیب برنامه‌ریزی‌شده برای هر حوزه شامل ۵ تمرین Advanced، هفت Expert، پنج Master و سه Research است.

## تمرین‌های منتشرشده

| شناسه | موضوع | فایل‌ها |
|---|---|---|
| PY-001 | صف اولویت‌دار Async با جلوگیری از گرسنگی | [مسئله و آموزش](challenges/06-asyncio/PY-001.md) · [کد](solutions/PY_001/solution.py) · [تست](tests/test_py001.py) |
| PY-002 | کش Thread-Safe با TTL و Single-Flight | [مسئله و آموزش](challenges/07-memory-performance/PY-002.md) · [کد](solutions/PY_002/solution.py) · [تست](tests/test_py002.py) |
| PY-003 | Descriptor اعتبارسنج با پیش‌فرض مستقل برای هر نمونه | [فارسی](challenges/01-python-internals/PY-003.fa.md) · [English](challenges/01-python-internals/PY-003.en.md) · [Русский](challenges/01-python-internals/PY-003.ru.md) · [کد](solutions/PY_003/solution.py) · [تست](tests/test_py003.py) |
| PY-004 | مرتب‌سازی توپولوژیک پایدار و قطعی | [فارسی](challenges/04-algorithms/PY-004.fa.md) · [English](challenges/04-algorithms/PY-004.en.md) · [Русский](challenges/04-algorithms/PY-004.ru.md) · [کد](solutions/PY_004/solution.py) · [تست](tests/test_py004.py) |
| PY-005 | زمان‌بندی Retry نمایی با Jitter محدود | [فارسی](challenges/03-functional/PY-005.fa.md) · [English](challenges/03-functional/PY-005.en.md) · [Русский](challenges/03-functional/PY-005.ru.md) · [کد](solutions/PY_005/solution.py) · [تست](tests/test_py005.py) |
| PY-006 | سلول نتیجهٔ یک‌بارانتشار با تضمین هم‌زمانی | [فارسی](challenges/05-concurrency/PY-006.fa.md) · [English](challenges/05-concurrency/PY-006.en.md) · [Русский](challenges/05-concurrency/PY-006.ru.md) · [کد](solutions/PY_006/solution.py) · [تست](tests/test_py006.py) |
| PY-007 | Decoder جریانی JSON Lines با حافظهٔ محدود | [فارسی](challenges/14-data-science/PY-007.fa.md) · [English](challenges/14-data-science/PY-007.en.md) · [Русский](challenges/14-data-science/PY-007.ru.md) · [کد](solutions/PY_007/solution.py) · [تست](tests/test_py007.py) |
| PY-008 | Decoder جریانی فریم‌های باینری با طول پیشوندی | [فارسی](challenges/09-networking/PY-008.fa.md) · [English](challenges/09-networking/PY-008.en.md) · [Русский](challenges/09-networking/PY-008.ru.md) · [کد](solutions/PY_008/solution.py) · [تست](tests/test_py008.py) |
| PY-009 | Descriptor اعتبارسنج با فرادادهٔ ایمن در وراثت | [فارسی](challenges/02-oop/PY-009.fa.md) · [English](challenges/02-oop/PY-009.en.md) · [Русский](challenges/02-oop/PY-009.ru.md) · [کد](solutions/PY_009/solution.py) · [تست](tests/test_py009.py) |
| PY-010 | Outbox درون‌پردازه‌ای هم‌زمان و Idempotent | [فارسی](challenges/08-design-patterns/PY-010.fa.md) · [English](challenges/08-design-patterns/PY-010.en.md) · [Русский](challenges/08-design-patterns/PY-010.ru.md) · [کد](solutions/PY_010/solution.py) · [تست](tests/test_py010.py) |
| PY-011 | کنترل هم‌زمانی خوش‌بینانه با SQLite | [فارسی](challenges/11-databases/PY-011.fa.md) · [English](challenges/11-databases/PY-011.en.md) · [Русский](challenges/11-databases/PY-011.ru.md) · [کد](solutions/PY_011/solution.py) · [تست](tests/test_py011.py) |
| PY-012 | دفاع چندسکویی در برابر Path Traversal آرشیو | [فارسی](challenges/12-security/PY-012.fa.md) · [English](challenges/12-security/PY-012.en.md) · [Русский](challenges/12-security/PY-012.ru.md) · [کد](solutions/PY_012/solution.py) · [تست](tests/test_py012.py) |
| PY-013 | تزریق قطعی خطا برای آزمون بازیابی | [فارسی](challenges/13-testing/PY-013.fa.md) · [English](challenges/13-testing/PY-013.en.md) · [Русский](challenges/13-testing/PY-013.ru.md) · [کد](solutions/PY_013/solution.py) · [تست](tests/test_py013.py) |
| PY-014 | رجیستری محدود کلیدهای Idempotency با Claim اتمی | [فارسی](challenges/10-distributed-systems/PY-014.fa.md) · [English](challenges/10-distributed-systems/PY-014.en.md) · [Русский](challenges/10-distributed-systems/PY-014.ru.md) · [کد](solutions/PY_014/solution.py) · [تست](tests/test_py014.py) |
| PY-015 | پارسر Pratt با تقدم صریح و موقعیت منبع | [فارسی](challenges/15-compiler-tooling/PY-015.fa.md) · [English](challenges/15-compiler-tooling/PY-015.en.md) · [Русский](challenges/15-compiler-tooling/PY-015.ru.md) · [کد](solutions/PY_015/solution.py) · [تست](tests/test_py015.py) |
| PY-016 | برآورد کوانتایل جریانی با الگوریتم P² | [فارسی](challenges/14-data-science/PY-016.fa.md) · [English](challenges/14-data-science/PY-016.en.md) · [Русский](challenges/14-data-science/PY-016.ru.md) · [کد](solutions/PY_016/solution.py) · [تست](tests/test_py016.py) |
| PY-017 | نگاشت هویتی ضعیف با ایمنی چرخه عمر در برابر ABA | [فارسی](challenges/01-python-internals/PY-017.fa.md) · [English](challenges/01-python-internals/PY-017.en.md) · [Русский](challenges/01-python-internals/PY-017.ru.md) · [کد](solutions/PY_017/solution.py) · [تست](tests/test_py017.py) |
| PY-018 | گراف وابستگی Descriptor با تشخیص چرخه | [فارسی](challenges/02-oop/PY-018.fa.md) · [English](challenges/02-oop/PY-018.en.md) · [Русский](challenges/02-oop/PY-018.ru.md) · [کد](solutions/PY_018/solution.py) · [تست](tests/test_py018.py) |
| PY-019 | ادغام پایدار K-راهه برای جریان‌های مرتب | [فارسی](challenges/04-algorithms/PY-019.fa.md) · [English](challenges/04-algorithms/PY-019.en.md) · [Русский](challenges/04-algorithms/PY-019.ru.md) · [کد](solutions/PY_019/solution.py) · [تست](tests/test_py019.py) |
| PY-020 | اجرای Async محدود با حفظ ترتیب خروجی | [فارسی](challenges/06-asyncio/PY-020.fa.md) · [English](challenges/06-asyncio/PY-020.en.md) · [Русский](challenges/06-asyncio/PY-020.ru.md) · [کد](solutions/PY_020/solution.py) · [تست](tests/test_py020.py) |
| PY-021 | محدودسازی مسیر فایل‌سیستم با آگاهی از Symlink | [فارسی](challenges/12-security/PY-021.fa.md) · [English](challenges/12-security/PY-021.en.md) · [Русский](challenges/12-security/PY-021.ru.md) · [کد](solutions/PY_021/solution.py) · [تست](tests/test_py021.py) |
| PY-022 | صف Lease تراکنشی با SQLite | [فارسی](challenges/11-databases/PY-022.fa.md) · [English](challenges/11-databases/PY-022.en.md) · [Русский](challenges/11-databases/PY-022.ru.md) · [کد](solutions/PY_022/solution.py) · [تست](tests/test_py022.py) |
| PY-023 | ماشین حالت Circuit Breaker قطعی و آزمون‌پذیر | [فارسی](challenges/13-testing/PY-023.fa.md) · [English](challenges/13-testing/PY-023.en.md) · [Русский](challenges/13-testing/PY-023.ru.md) · [کد](solutions/PY_023/solution.py) · [تست](tests/test_py023.py) |
| PY-024 | Descriptor کش‌شوندهٔ مستقل با امکان ابطال | [فارسی](challenges/01-python-internals/PY-024.fa.md) · [EN](challenges/01-python-internals/PY-024.en.md) · [RU](challenges/01-python-internals/PY-024.ru.md) · [کد](solutions/PY_024/solution.py) · [تست](tests/test_py024.py) |
| PY-025 | متاکلاس اعتبارسنج تداخل API عمومی در وراثت | [فارسی](challenges/02-oop/PY-025.fa.md) · [EN](challenges/02-oop/PY-025.en.md) · [RU](challenges/02-oop/PY-025.ru.md) · [کد](solutions/PY_025/solution.py) · [تست](tests/test_py025.py) |
| PY-026 | ادغام امن فرادادهٔ تغییرناپذیر در وراثت | [فارسی](challenges/01-python-internals/PY-026.fa.md) · [EN](challenges/01-python-internals/PY-026.en.md) · [RU](challenges/01-python-internals/PY-026.ru.md) · [کد](solutions/PY_026/solution.py) · [تست](tests/test_py026.py) |
| PY-027–PY-030 | رجیستری Observer، پیکربندی Copy-on-Write، Lazy Loader و اعتبارسنج امضا | [FA](challenges/01-python-internals/PY-027-030.fa.md) · [EN](challenges/01-python-internals/PY-027-030.en.md) · [RU](challenges/01-python-internals/PY-027-030.ru.md) · [کد](solutions/advanced_bank.py) · [تست](tests/test_advanced_bank.py) |
| PY-031 | ویژگی memoized سازگار با __slots__ | [فارسی](challenges/01-python-internals/PY-031.fa.md) · [English](challenges/01-python-internals/PY-031.en.md) · [Русский](challenges/01-python-internals/PY-031.ru.md) · [کد](solutions/PY_031/solution.py) · [تست](tests/test_py031.py) |
| PY-032 | نگاشت هویتی ضعیف و thread-safe برای کلیدهای غیرقابل‌هش | [فارسی](challenges/01-python-internals/PY-032.fa.md) · [English](challenges/01-python-internals/PY-032.en.md) · [Русский](challenges/01-python-internals/PY-032.ru.md) · [کد](solutions/PY_032/solution.py) · [تست](tests/test_py032.py) |
| PY-033 | override تو‌در‌توی تنظیمات context-local با ContextVar | [فارسی](challenges/01-python-internals/PY-033.fa.md) · [English](challenges/01-python-internals/PY-033.en.md) · [Русский](challenges/01-python-internals/PY-033.ru.md) · [کد](solutions/PY_033/solution.py) · [تست](tests/test_py033.py) |
| PY-034 | هیپ کمینهٔ اندیس‌دار با به‌روزرسانی کلید در O(log n) | [فارسی](challenges/04-algorithms/PY-034-043.fa.md) · [English](challenges/04-algorithms/PY-034-043.en.md) · [Русский](challenges/04-algorithms/PY-034-043.ru.md) · [کد](solutions/py034_043.py) · [تست](tests/test_py034_043.py) · CI در انتظار |
| PY-035 | کش با سیاست حذف کم‌استفاده‌ترین (LFU) | [فارسی](challenges/04-algorithms/PY-034-043.fa.md) · [English](challenges/04-algorithms/PY-034-043.en.md) · [Русский](challenges/04-algorithms/PY-034-043.ru.md) · [کد](solutions/py034_043.py) · [تست](tests/test_py034_043.py) · CI در انتظار |
| PY-036 | نگاشت بازه‌ای با انتساب محدوده | [فارسی](challenges/04-algorithms/PY-034-043.fa.md) · [English](challenges/04-algorithms/PY-034-043.en.md) · [Русский](challenges/04-algorithms/PY-034-043.ru.md) · [کد](solutions/py034_043.py) · [تست](tests/test_py034_043.py) · CI در انتظار |
| PY-037 | مرتب‌سازی ادغامی خارجی | [فارسی](challenges/04-algorithms/PY-034-043.fa.md) · [English](challenges/04-algorithms/PY-034-043.en.md) · [Русский](challenges/04-algorithms/PY-034-043.ru.md) · [کد](solutions/py034_043.py) · [تست](tests/test_py034_043.py) · CI در انتظار |
| PY-038 | جست‌وجوی کوتاه‌ترین مسیر با الگوریتم A* | [فارسی](challenges/04-algorithms/PY-034-043.fa.md) · [English](challenges/04-algorithms/PY-034-043.en.md) · [Русский](challenges/04-algorithms/PY-034-043.ru.md) · [کد](solutions/py034_043.py) · [تست](tests/test_py034_043.py) · CI در انتظار |
| PY-039 | بلندترین زیررشته بدون نویسهٔ تکراری | [فارسی](challenges/04-algorithms/PY-034-043.fa.md) · [English](challenges/04-algorithms/PY-034-043.en.md) · [Русский](challenges/04-algorithms/PY-034-043.ru.md) · [کد](solutions/py034_043.py) · [تست](tests/test_py034_043.py) · CI در انتظار |
| PY-040 | اتوماتای پسوندی (Suffix Automaton) | [فارسی](challenges/04-algorithms/PY-034-043.fa.md) · [English](challenges/04-algorithms/PY-034-043.en.md) · [Русский](challenges/04-algorithms/PY-034-043.ru.md) · [کد](solutions/py034_043.py) · [تست](tests/test_py034_043.py) · CI در انتظار |
| PY-041 | استخراج Top-K به‌صورت جریانی | [فارسی](challenges/04-algorithms/PY-034-043.fa.md) · [English](challenges/04-algorithms/PY-034-043.en.md) · [Русский](challenges/04-algorithms/PY-034-043.ru.md) · [کد](solutions/py034_043.py) · [تست](tests/test_py034_043.py) · CI در انتظار |
| PY-042 | ساختار مجموعه‌های مجزا با قابلیت بازگشت (Rollback DSU) | [فارسی](challenges/04-algorithms/PY-034-043.fa.md) · [English](challenges/04-algorithms/PY-034-043.en.md) · [Русский](challenges/04-algorithms/PY-034-043.ru.md) · [کد](solutions/py034_043.py) · [تست](tests/test_py034_043.py) · CI در انتظار |
| PY-043 | درخت بازه‌ای پایدار (Persistent Segment Tree) | [فارسی](challenges/04-algorithms/PY-034-043.fa.md) · [English](challenges/04-algorithms/PY-034-043.en.md) · [Русский](challenges/04-algorithms/PY-034-043.ru.md) · [کد](solutions/py034_043.py) · [تست](tests/test_py034_043.py) · CI در انتظار |

## راه‌اندازی محیط توسعه

Python نسخهٔ ۳.۱۱ یا جدیدتر پیشنهاد می‌شود.

```bash
python -m venv .venv
```

فعال‌سازی محیط مجازی:

- Windows PowerShell: `.venv\\Scripts\\Activate.ps1`
- Linux/macOS: `source .venv/bin/activate`

سپس وابستگی‌های توسعه را نصب و بررسی‌ها را اجرا کنید:

```bash
python -m pip install -e ".[dev]"
python -m pytest -v
ruff check .
```

pytest تست‌ها را اجرا می‌کند، pytest-asyncio برای تست coroutineها به کار می‌رود و Ruff سبک کد و تعدادی از خطاهای قابل‌شناسایی ایستا را بررسی می‌کند. GitHub Actions نیز همین کنترل‌های تعریف‌شده را روی نسخه‌های پشتیبانی‌شدهٔ Python اجرا می‌کند.

## رویکرد مهندسی

اول مطمئن شوید کد درست کار می‌کند؛ بعد به فکر بهینه‌سازی باشید. تست‌ها را به ورودی معمول محدود نکنید و مسیرهای خطا و حالت‌های مرزی را هم پوشش دهید. سبزشدن تست‌ها فقط یعنی سناریوهای نوشته‌شده موفق بوده‌اند، نه اینکه کد برای هر محیط عملیاتی آماده است. محدودیت‌های هر راه‌حل باید روشن و بی‌پرده نوشته شوند.

## مطالعهٔ بیشتر

- [راهنمای آموزشی فارسی](docs/learning-guide.fa.md)
- [سطح‌بندی دشواری](docs/difficulty-levels.md)
- [راهنمای نگارش راه‌حل](docs/solution-guidelines.md)
- [نقشهٔ راه یادگیری](docs/learning-roadmap.md)
- [راهنمای مشارکت](CONTRIBUTING.md)

مجوز پروژه MIT است.


## بانک ۱۰۰ تمرین جدید

۱۰۰ صورت‌مسئله با شناسه‌های PY-024 تا PY-123 در [بانک ۱۰۰ تمرین](challenges/EXERCISE-BANK-100.md) قرار گرفته‌اند. موارد باقی‌مانده تا زمان تکمیل مستندات سه‌زبانه، کد، تست و CI در آمار تمرین‌های کامل شمرده نمی‌شوند.

## آزمایشگاه پروژه‌های جدید (PY-124 تا PY-173)

[مشاهده ۵۰ شرح پروژه و تمرین جدید](challenges/PROJECT-LAB-124-173.md). این موارد در حال حاضر شرح مسئله و معیار پذیرش هستند، نه پیاده‌سازی تکمیل‌شده؛ تا زمان افزودن راه‌حل مرجع، تست‌ها و تأیید CI به آمار تمرین‌های کامل اضافه نمی‌شوند.


## تمرین‌های برنامه‌نویسی تابعی (PY-044 تا PY-048)

- [PY-044 — ترانسدیوسرهای ترکیبی Map/Filter/Take](challenges/03-functional/PY-044.fa.md) · [English](challenges/03-functional/PY-044.en.md) · [Русский](challenges/03-functional/PY-044.ru.md) · [کد](solutions/PY_044/solution.py) · [تست](tests/test_py044.py)
- [PY-045 — حافظه‌سازی محدود با کلیدهای دارای نوع](challenges/03-functional/PY-045.fa.md) · [English](challenges/03-functional/PY-045.en.md) · [Русский](challenges/03-functional/PY-045.ru.md) · [کد](solutions/PY_045/solution.py) · [تست](tests/test_py045.py)
- [PY-046 — ترکیب‌گر تلاش مجدد با ساعت و جیتر تزریق‌شده](challenges/03-functional/PY-046.fa.md) · [English](challenges/03-functional/PY-046.en.md) · [Русский](challenges/03-functional/PY-046.ru.md) · [کد](solutions/PY_046/solution.py) · [تست](tests/test_py046.py)
- [PY-047 — خط لوله کوتاه‌مدار با شکست نوع‌دار](challenges/03-functional/PY-047.fa.md) · [English](challenges/03-functional/PY-047.en.md) · [Русский](challenges/03-functional/PY-047.ru.md) · [کد](solutions/PY_047/solution.py) · [تست](tests/test_py047.py)
- [PY-048 — گروه‌بندی جریانی برای کلیدهای غیرپیوسته](challenges/03-functional/PY-048.fa.md) · [English](challenges/03-functional/PY-048.en.md) · [Русский](challenges/03-functional/PY-048.ru.md) · [کد](solutions/PY_048/solution.py) · [تست](tests/test_py048.py)


## PY-059–PY-063 — مهندسی هم‌زمانی

- [PY-059 — استخر منابع ناهمگام ایمن در برابر لغو](challenges/05-concurrency/PY-059.fa.md) · [EN](challenges/05-concurrency/PY-059.en.md) · [FA](challenges/05-concurrency/PY-059.fa.md) · [RU](challenges/05-concurrency/PY-059.ru.md) · [Code](solutions/py059_063.py) · [Tests](tests/test_py059_063.py) — Expert
- [PY-060 — آشکارساز بن‌بست مبتنی بر گراف انتظار](challenges/05-concurrency/PY-060.fa.md) · [EN](challenges/05-concurrency/PY-060.en.md) · [FA](challenges/05-concurrency/PY-060.fa.md) · [RU](challenges/05-concurrency/PY-060.ru.md) · [Code](solutions/py059_063.py) · [Tests](tests/test_py059_063.py) — Research
- [PY-061 — محدودکننده Token Bucket با ساعت یکنواخت تزریقی](challenges/05-concurrency/PY-061.fa.md) · [EN](challenges/05-concurrency/PY-061.en.md) · [FA](challenges/05-concurrency/PY-061.fa.md) · [RU](challenges/05-concurrency/PY-061.ru.md) · [Code](solutions/py059_063.py) · [Tests](tests/test_py059_063.py) — Advanced
- [PY-062 — نگاشت قفل مستقل برای هر کلید با حذف ایمن](challenges/05-concurrency/PY-062.fa.md) · [EN](challenges/05-concurrency/PY-062.en.md) · [FA](challenges/05-concurrency/PY-062.fa.md) · [RU](challenges/05-concurrency/PY-062.ru.md) · [Code](solutions/py059_063.py) · [Tests](tests/test_py059_063.py) — Master
- [PY-063 — شبیه‌ساز قطعی زمان‌بند Work-Stealing](challenges/05-concurrency/PY-063.fa.md) · [EN](challenges/05-concurrency/PY-063.en.md) · [FA](challenges/05-concurrency/PY-063.fa.md) · [RU](challenges/05-concurrency/PY-063.ru.md) · [Code](solutions/py059_063.py) · [Tests](tests/test_py059_063.py) — Research

تعداد راهنماها، پیاده‌سازی‌ها و تست‌های Commit‌شده: **۴۳ از ۳۰۰**. CI جداگانه بررسی می‌شود.
