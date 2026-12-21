# Project Lab — PY-124 تا PY-173

این مجموعه شامل **۵۰ شرح تمرین و پروژه جدید** است. موارد از PY-124 تا PY-173 شماره‌گذاری شده‌اند و حوزه‌های الگوریتم، معماری، هم‌روندی، شبکه، سامانه‌های توزیع‌شده، پایگاه داده، امنیت دفاعی، آزمون، علم داده، یادگیری ماشین و ابزارهای توسعه را پوشش می‌دهند.

**وضعیت شفاف:** این فایل‌ها مشخصات و معیار پذیرش پروژه‌ها هستند؛ به معنی پیاده‌سازی کامل، وجود راه‌حل مرجع یا عبور از CI نیستند. هر مورد پیش از اعلام تکمیل باید کد، تست خودکار، مستندات اجرا و بازبینی مستقل داشته باشد.

## فهرست پروژه‌ها و تمرین‌ها

### PY-124 — Incremental Top-K Stream Engine
- **حوزه:** Algorithms | **سطح:** Advanced | **نوع:** Exercise
- **هدف و دامنه:** جریان داده را با حافظه متناسب با k پردازش کن و k عنصر برتر را با tie-breaking قطعی نگه دار؛ حذف داده منقضی و تغییر k را پوشش بده.
- **معیار پذیرش:** خروجی با مرتب‌سازی مرجع یکسان، حافظه O(k) و تست داده تکراری/جریان خالی.
- **تحویل‌دادنی‌ها:** پیاده‌سازی ماژولار با type hints، تست‌های unit و در صورت نیاز integration، README شامل نصب و نمونه اجرا، تحلیل trade-off و محدودیت‌ها.

### PY-125 — External Merge Sort Toolkit
- **حوزه:** Algorithms | **سطح:** Advanced | **نوع:** Project
- **هدف و دامنه:** ابزار مرتب‌سازی فایل بزرگ‌تر از RAM با chunkهای قابل تنظیم، ادغام چندمرحله‌ای، فایل موقت امن و پاک‌سازی هنگام خطا بساز.
- **معیار پذیرش:** خروجی مرتب و پایدار، حافظه محدود، بازیابی/پاک‌سازی فایل موقت و تست فایل بزرگ.
- **تحویل‌دادنی‌ها:** پیاده‌سازی ماژولار با type hints، تست‌های unit و در صورت نیاز integration، README شامل نصب و نمونه اجرا، تحلیل trade-off و محدودیت‌ها.

### PY-126 — Graph Shortest-Path Laboratory
- **حوزه:** Algorithms | **سطح:** Advanced | **نوع:** Exercise
- **هدف و دامنه:** Dijkstra، Bellman-Ford و A* را روی گراف وزن‌دار پیاده‌سازی و benchmark منصفانه کن؛ وزن منفی و heuristic را مدیریت کن.
- **معیار پذیرش:** نتایج معتبر با مرجع منطبق؛ رد وزن منفی در Dijkstra؛ A* با heuristic مجاز بهینه.
- **تحویل‌دادنی‌ها:** پیاده‌سازی ماژولار با type hints، تست‌های unit و در صورت نیاز integration، README شامل نصب و نمونه اجرا، تحلیل trade-off و محدودیت‌ها.

### PY-127 — Persistent Trie Autocomplete
- **حوزه:** Algorithms | **سطح:** Advanced | **نوع:** Project
- **هدف و دامنه:** autocomplete نسخه‌پذیر با trie، درج/حذف، جست‌وجوی prefix، رتبه‌بندی فراوانی و snapshot بساز.
- **معیار پذیرش:** نسخه قبلی immutable بماند؛ رتبه‌بندی قطعی و اشتراک ساختاری حافظه مستند شود.
- **تحویل‌دادنی‌ها:** پیاده‌سازی ماژولار با type hints، تست‌های unit و در صورت نیاز integration، README شامل نصب و نمونه اجرا، تحلیل trade-off و محدودیت‌ها.

### PY-128 — Approximate Membership Filter
- **حوزه:** Algorithms | **سطح:** Advanced | **نوع:** Exercise
- **هدف و دامنه:** Bloom Filter با محاسبه m و k از n و نرخ خطای هدف بساز و false-positive تجربی را اندازه بگیر.
- **معیار پذیرش:** فرمول و اندازه‌گیری گزارش شود؛ در سناریوی استاندارد false-negative رخ ندهد.
- **تحویل‌دادنی‌ها:** پیاده‌سازی ماژولار با type hints، تست‌های unit و در صورت نیاز integration، README شامل نصب و نمونه اجرا، تحلیل trade-off و محدودیت‌ها.

### PY-129 — Immutable Domain Model
- **حوزه:** OOP & Design | **سطح:** Intermediate | **نوع:** Exercise
- **هدف و دامنه:** مدل immutable سفارش و اقلام با اعتبارسنجی دامنه طراحی کن؛ عملیات تغییر باید نمونه جدید بسازد.
- **معیار پذیرش:** هیچ مسیر عمومی state قبلی را تغییر ندهد؛ خطاهای دامنه مشخص و تست‌شده باشند.
- **تحویل‌دادنی‌ها:** پیاده‌سازی ماژولار با type hints، تست‌های unit و در صورت نیاز integration، README شامل نصب و نمونه اجرا، تحلیل trade-off و محدودیت‌ها.

### PY-130 — Plugin Registry with Version Constraints
- **حوزه:** OOP & Design | **سطح:** Advanced | **نوع:** Project
- **هدف و دامنه:** رجیستری افزونه با ثبت، کشف، بارگذاری lazy، dependency cycle و بازه نسخه بساز.
- **معیار پذیرش:** چرخه پیش از load شناسایی؛ انتخاب نسخه deterministic؛ کد ناشناس امن فرض نشود.
- **تحویل‌دادنی‌ها:** پیاده‌سازی ماژولار با type hints، تست‌های unit و در صورت نیاز integration، README شامل نصب و نمونه اجرا، تحلیل trade-off و محدودیت‌ها.

### PY-131 — Event-Sourced Aggregate
- **حوزه:** Architecture | **سطح:** Advanced | **نوع:** Project
- **هدف و دامنه:** حساب یا سبد خرید مبتنی بر event log تغییرناپذیر، replay، snapshot و schema versioning بساز.
- **معیار پذیرش:** replay کامل و snapshot به state یکسان برسند؛ migration رویداد قدیمی مستند باشد.
- **تحویل‌دادنی‌ها:** پیاده‌سازی ماژولار با type hints، تست‌های unit و در صورت نیاز integration، README شامل نصب و نمونه اجرا، تحلیل trade-off و محدودیت‌ها.

### PY-132 — Policy-Based Validation Engine
- **حوزه:** OOP & Design | **سطح:** Intermediate | **نوع:** Project
- **هدف و دامنه:** موتور قواعد اعتبارسنجی قابل ترکیب با AND/OR، خطاهای ساخت‌یافته و localization بساز.
- **معیار پذیرش:** هر خطا code و path پایدار داشته باشد؛ short-circuit قابل تنظیم و آزمون باشد.
- **تحویل‌دادنی‌ها:** پیاده‌سازی ماژولار با type hints، تست‌های unit و در صورت نیاز integration، README شامل نصب و نمونه اجرا، تحلیل trade-off و محدودیت‌ها.

### PY-133 — Dependency Injection Container
- **حوزه:** Architecture | **سطح:** Advanced | **نوع:** Project
- **هدف و دامنه:** DI container با lifetimeهای transient/singleton/scoped، factory، resolution lazy و تشخیص چرخه بساز.
- **معیار پذیرش:** چرخه پیام روشن بدهد؛ منابع scoped در پایان scope آزاد شوند.
- **تحویل‌دادنی‌ها:** پیاده‌سازی ماژولار با type hints، تست‌های unit و در صورت نیاز integration، README شامل نصب و نمونه اجرا، تحلیل trade-off و محدودیت‌ها.

### PY-134 — Bounded Async Work Queue
- **حوزه:** Concurrency | **سطح:** Advanced | **نوع:** Project
- **هدف و دامنه:** صف asyncio با ظرفیت محدود، backpressure، worker، shutdown و لغو امن بساز.
- **معیار پذیرش:** صف از ظرفیت عبور نکند؛ shutdown task گم نکند؛ خطای worker قابل مشاهده باشد.
- **تحویل‌دادنی‌ها:** پیاده‌سازی ماژولار با type hints، تست‌های unit و در صورت نیاز integration، README شامل نصب و نمونه اجرا، تحلیل trade-off و محدودیت‌ها.

### PY-135 — Structured Task Supervisor
- **حوزه:** Concurrency | **سطح:** Advanced | **نوع:** Exercise
- **هدف و دامنه:** supervisor برای coroutineها با سیاست fail-fast یا collect-errors و جمع‌آوری فرزندان طراحی کن.
- **معیار پذیرش:** پس از خروج scope task یتیم نماند؛ خطاها حفظ و cancellation منتقل شود.
- **تحویل‌دادنی‌ها:** پیاده‌سازی ماژولار با type hints، تست‌های unit و در صورت نیاز integration، README شامل نصب و نمونه اجرا، تحلیل trade-off و محدودیت‌ها.

### PY-136 — Async Rate Limiter
- **حوزه:** Concurrency | **سطح:** Advanced | **نوع:** Project
- **هدف و دامنه:** token-bucket async rate limiter با burst، clock تزریقی و fairness مشخص پیاده کن.
- **معیار پذیرش:** نرخ در بازه بلندمدت محدود؛ تست بدون sleep واقعی و با زمان مجازی اجرا شود.
- **تحویل‌دادنی‌ها:** پیاده‌سازی ماژولار با type hints، تست‌های unit و در صورت نیاز integration، README شامل نصب و نمونه اجرا، تحلیل trade-off و محدودیت‌ها.

### PY-137 — Thread-Safe Cache with Single Flight
- **حوزه:** Concurrency | **سطح:** Advanced | **نوع:** Project
- **هدف و دامنه:** کش thread-safe با TTL، eviction و single-flight بساز تا miss هم‌زمان یک کلید فقط یک محاسبه ایجاد کند.
- **معیار پذیرش:** کلیدهای متفاوت موازی بمانند؛ exception همه waiterها را آزاد کند.
- **تحویل‌دادنی‌ها:** پیاده‌سازی ماژولار با type hints، تست‌های unit و در صورت نیاز integration، README شامل نصب و نمونه اجرا، تحلیل trade-off و محدودیت‌ها.

### PY-138 — Cancellation-Safe Pipeline
- **حوزه:** Concurrency | **سطح:** Advanced | **نوع:** Exercise
- **هدف و دامنه:** pipeline چندمرحله‌ای بساز که در cancellation منابع را آزاد و commit/rollback را درست مدیریت کند.
- **معیار پذیرش:** منابع بسته شوند؛ داده نیمه‌کاره موفق ثبت نشود؛ CancelledError بی‌دلیل بلعیده نشود.
- **تحویل‌دادنی‌ها:** پیاده‌سازی ماژولار با type hints، تست‌های unit و در صورت نیاز integration، README شامل نصب و نمونه اجرا، تحلیل trade-off و محدودیت‌ها.

### PY-139 — HTTP Client with Retry Budget
- **حوزه:** Networking | **سطح:** Advanced | **نوع:** Project
- **هدف و دامنه:** HTTP client با timeout کل، retry محدود، backoff، jitter، Retry-After و تشخیص خطای transient بساز.
- **معیار پذیرش:** retry بی‌نهایت ممنوع؛ deadline رعایت؛ idempotency و transport ساختگی تست شوند.
- **تحویل‌دادنی‌ها:** پیاده‌سازی ماژولار با type hints، تست‌های unit و در صورت نیاز integration، README شامل نصب و نمونه اجرا، تحلیل trade-off و محدودیت‌ها.

### PY-140 — Minimal HTTP/1.1 Parser
- **حوزه:** Networking | **سطح:** Expert | **نوع:** Exercise
- **هدف و دامنه:** parser آموزشی request line و header با CRLF، ورودی ناقص و محدودیت اندازه بنویس؛ برای production معرفی نکن.
- **معیار پذیرش:** ورودی malformed کنترل‌شده رد؛ header بزرگ محدود؛ تست مرزی و fuzz پایه.
- **تحویل‌دادنی‌ها:** پیاده‌سازی ماژولار با type hints، تست‌های unit و در صورت نیاز integration، README شامل نصب و نمونه اجرا، تحلیل trade-off و محدودیت‌ها.

### PY-141 — WebSocket Room Server
- **حوزه:** Networking | **سطح:** Advanced | **نوع:** Project
- **هدف و دامنه:** سرور اتاق WebSocket با عضویت، broadcast، disconnect، schema پیام و محدودیت اندازه بساز.
- **معیار پذیرش:** قطع اتصال cleanup شود؛ پیام نامعتبر broadcast نشود؛ چند client هم‌زمان تست شوند.
- **تحویل‌دادنی‌ها:** پیاده‌سازی ماژولار با type hints، تست‌های unit و در صورت نیاز integration، README شامل نصب و نمونه اجرا، تحلیل trade-off و محدودیت‌ها.

### PY-142 — Circuit Breaker and Bulkhead
- **حوزه:** Distributed Systems | **سطح:** Advanced | **نوع:** Exercise
- **هدف و دامنه:** circuit breaker با حالت‌های closed/open/half-open و bulkhead با clock تزریقی بساز.
- **معیار پذیرش:** تغییر حالت با زمان مجازی تست؛ تعداد probe محدود؛ کندی یک سرویس کل ظرفیت را نگیرد.
- **تحویل‌دادنی‌ها:** پیاده‌سازی ماژولار با type hints، تست‌های unit و در صورت نیاز integration، README شامل نصب و نمونه اجرا، تحلیل trade-off و محدودیت‌ها.

### PY-143 — Idempotent Job Processor
- **حوزه:** Distributed Systems | **سطح:** Advanced | **نوع:** Project
- **هدف و دامنه:** پردازشگر job با idempotency key، retry، وضعیت و recovery در پنجره شکست بین اثر جانبی و ثبت وضعیت بساز.
- **معیار پذیرش:** اجرای مجدد اثر تکراری نسازد؛ مرزهای شکست و بازیابی مستند شوند.
- **تحویل‌دادنی‌ها:** پیاده‌سازی ماژولار با type hints، تست‌های unit و در صورت نیاز integration، README شامل نصب و نمونه اجرا، تحلیل trade-off و محدودیت‌ها.

### PY-144 — SQLite Transactional Repository
- **حوزه:** Databases | **سطح:** Intermediate | **نوع:** Project
- **هدف و دامنه:** repository با جداسازی دامنه از SQL، transaction، rollback، migration و query parameterization بساز.
- **معیار پذیرش:** rollback کامل؛ تست DB موقت و مستقل؛ مدیریت connection روشن.
- **تحویل‌دادنی‌ها:** پیاده‌سازی ماژولار با type hints، تست‌های unit و در صورت نیاز integration، README شامل نصب و نمونه اجرا، تحلیل trade-off و محدودیت‌ها.

### PY-145 — Schema Migration Runner
- **حوزه:** Databases | **سطح:** Advanced | **نوع:** Project
- **هدف و دامنه:** migration runner با نسخه‌بندی، checksum، ثبت اجرا و قفل اجرای هم‌زمان طراحی کن.
- **معیار پذیرش:** migration دوباره اجرا نشود؛ شکست نیمه‌راه رفتار مستند و قابل بازیابی داشته باشد.
- **تحویل‌دادنی‌ها:** پیاده‌سازی ماژولار با type hints، تست‌های unit و در صورت نیاز integration، README شامل نصب و نمونه اجرا، تحلیل trade-off و محدودیت‌ها.

### PY-146 — Change Data Capture Simulator
- **حوزه:** Data Engineering | **سطح:** Advanced | **نوع:** Project
- **هدف و دامنه:** شبیه‌ساز CDC با create/update/delete، offset، replay، duplicate delivery و consumer بساز.
- **معیار پذیرش:** replay قابل پیش‌بینی؛ duplicate تشخیص‌پذیر؛ ترتیب per-key حفظ شود.
- **تحویل‌دادنی‌ها:** پیاده‌سازی ماژولار با type hints، تست‌های unit و در صورت نیاز integration، README شامل نصب و نمونه اجرا، تحلیل trade-off و محدودیت‌ها.

### PY-147 — Query Plan Inspector
- **حوزه:** Databases | **سطح:** Advanced | **نوع:** Exercise
- **هدف و دامنه:** EXPLAIN QUERY PLAN در SQLite را parse و scan/index usage را با heuristicهای شفاف گزارش کن.
- **معیار پذیرش:** fixtureها خروجی پایدار بدهند؛ heuristic ادعای قطعی بهینه‌بودن نکند.
- **تحویل‌دادنی‌ها:** پیاده‌سازی ماژولار با type hints، تست‌های unit و در صورت نیاز integration، README شامل نصب و نمونه اجرا، تحلیل trade-off و محدودیت‌ها.

### PY-148 — Resumable ETL Pipeline
- **حوزه:** Data Engineering | **سطح:** Advanced | **نوع:** Project
- **هدف و دامنه:** ETL مرحله‌ای با batch، checkpoint اتمیک، dead-letter و ادامه پس از توقف بساز.
- **معیار پذیرش:** اجرای مجدد batch داده تکراری نسازد؛ خرابی بین مرحله‌ها قابل بازیابی باشد.
- **تحویل‌دادنی‌ها:** پیاده‌سازی ماژولار با type hints، تست‌های unit و در صورت نیاز integration، README شامل نصب و نمونه اجرا، تحلیل trade-off و محدودیت‌ها.

### PY-149 — Secrets Redaction Library
- **حوزه:** Defensive Security | **سطح:** Advanced | **نوع:** Project
- **هدف و دامنه:** کتابخانه ماسک‌کردن token/password در log با الگوهای قابل تنظیم و ورودی ساخت‌یافته بساز.
- **معیار پذیرش:** هیچ secret خام در خروجی نمونه‌ها نباشد؛ Unicode و false-positive بررسی شوند.
- **تحویل‌دادنی‌ها:** پیاده‌سازی ماژولار با type hints، تست‌های unit و در صورت نیاز integration، README شامل نصب و نمونه اجرا، تحلیل trade-off و محدودیت‌ها.

### PY-150 — Secure Archive Extractor
- **حوزه:** Defensive Security | **سطح:** Advanced | **نوع:** Project
- **هدف و دامنه:** extractor امن در برابر path traversal و archive bomb با محدودیت حجم/تعداد فایل و سیاست symlink بساز.
- **معیار پذیرش:** هیچ فایل بیرون مقصد نوشته نشود؛ محدودیت پیش از مصرف بیش‌ازحد اعمال شود.
- **تحویل‌دادنی‌ها:** پیاده‌سازی ماژولار با type hints، تست‌های unit و در صورت نیاز integration، README شامل نصب و نمونه اجرا، تحلیل trade-off و محدودیت‌ها.

### PY-151 — Password Policy Auditor
- **حوزه:** Defensive Security | **سطح:** Intermediate | **نوع:** Exercise
- **هدف و دامنه:** ممیز سیاست گذرواژه با طول، denylist محلی، Unicode و راهنمای اصلاح بساز؛ گذرواژه را ذخیره/ارسال نکن.
- **معیار پذیرش:** ورودی در log ظاهر نشود؛ سیاست قابل تنظیم؛ از ادعای entropy قطعی پرهیز شود.
- **تحویل‌دادنی‌ها:** پیاده‌سازی ماژولار با type hints، تست‌های unit و در صورت نیاز integration، README شامل نصب و نمونه اجرا، تحلیل trade-off و محدودیت‌ها.

### PY-152 — Signed Configuration Loader
- **حوزه:** Defensive Security | **سطح:** Expert | **نوع:** Project
- **هدف و دامنه:** loader پیکربندی با canonicalization و امضای دیجیتال از کتابخانه معتبر طراحی کن.
- **معیار پذیرش:** tampering اعتبارسنجی را fail کند؛ کلید خصوصی در repo/log نباشد.
- **تحویل‌دادنی‌ها:** پیاده‌سازی ماژولار با type hints، تست‌های unit و در صورت نیاز integration، README شامل نصب و نمونه اجرا، تحلیل trade-off و محدودیت‌ها.

### PY-153 — Dependency Risk Reporter
- **حوزه:** Defensive Security | **سطح:** Advanced | **نوع:** Project
- **هدف و دامنه:** فایل lock را تحلیل و گزارش نسخه، license و advisory با منبع داده قابل تعویض تولید کن.
- **معیار پذیرش:** JSON/SARIF؛ fixture تکرارپذیر؛ نبود داده معادل نبود آسیب‌پذیری تلقی نشود.
- **تحویل‌دادنی‌ها:** پیاده‌سازی ماژولار با type hints، تست‌های unit و در صورت نیاز integration، README شامل نصب و نمونه اجرا، تحلیل trade-off و محدودیت‌ها.

### PY-154 — Property-Based Test Suite
- **حوزه:** Testing | **سطح:** Advanced | **نوع:** Exercise
- **هدف و دامنه:** برای ماژول الگوریتمی invariant تعریف و با Hypothesis تست تصادفی و shrinking اجرا کن.
- **معیار پذیرش:** خطای کشف‌شده regression test شود؛ مثال شکست قابل بازتولید باشد.
- **تحویل‌دادنی‌ها:** پیاده‌سازی ماژولار با type hints، تست‌های unit و در صورت نیاز integration، README شامل نصب و نمونه اجرا، تحلیل trade-off و محدودیت‌ها.

### PY-155 — Mutation Testing Evaluation
- **حوزه:** Testing | **سطح:** Advanced | **نوع:** Project
- **هدف و دامنه:** mutation testing اجرا و mutantهای زنده و equivalent را تحلیل کن؛ mutation score را تنها معیار کیفیت ندان.
- **معیار پذیرش:** نتیجه تکرارپذیر؛ محدودیت‌ها و mutantهای معادل مستند شوند.
- **تحویل‌دادنی‌ها:** پیاده‌سازی ماژولار با type hints، تست‌های unit و در صورت نیاز integration، README شامل نصب و نمونه اجرا، تحلیل trade-off و محدودیت‌ها.

### PY-156 — Deterministic Test Data Factory
- **حوزه:** Testing | **سطح:** Intermediate | **نوع:** Project
- **هدف و دامنه:** factory داده تست با seed، رابطه entityها و override صریح بساز.
- **معیار پذیرش:** seed یکسان خروجی یکسان؛ تست‌ها مستقل از ترتیب اجرا باشند.
- **تحویل‌دادنی‌ها:** پیاده‌سازی ماژولار با type hints، تست‌های unit و در صورت نیاز integration، README شامل نصب و نمونه اجرا، تحلیل trade-off و محدودیت‌ها.

### PY-157 — Contract Testing Harness
- **حوزه:** Testing | **سطح:** Advanced | **نوع:** Project
- **هدف و دامنه:** چارچوب سازگاری producer/consumer برای پیام JSON با schema version و backward compatibility بساز.
- **معیار پذیرش:** تغییر ناسازگار دقیق رد شود؛ گزارش مسیر فیلد را نشان دهد.
- **تحویل‌دادنی‌ها:** پیاده‌سازی ماژولار با type hints، تست‌های unit و در صورت نیاز integration، README شامل نصب و نمونه اجرا، تحلیل trade-off و محدودیت‌ها.

### PY-158 — Performance Regression Gate
- **حوزه:** Quality Engineering | **سطح:** Advanced | **نوع:** Project
- **هدف و دامنه:** benchmark runner با baseline، warmup، تکرار، variance و threshold آماری بساز.
- **معیار پذیرش:** هشدار با داده کافی صادر شود؛ نویز به regression قطعی تعبیر نشود.
- **تحویل‌دادنی‌ها:** پیاده‌سازی ماژولار با type hints، تست‌های unit و در صورت نیاز integration، README شامل نصب و نمونه اجرا، تحلیل trade-off و محدودیت‌ها.

### PY-159 — Streaming CSV Profiler
- **حوزه:** Data Science | **سطح:** Intermediate | **نوع:** Project
- **هدف و دامنه:** پروفایل‌گر CSV بزرگ با missing values، نوع احتمالی و cardinality تقریبی بدون بارگذاری کامل بساز.
- **معیار پذیرش:** مصرف حافظه تقریباً ثابت؛ encoding و ردیف خراب سیاست روشن داشته باشند.
- **تحویل‌دادنی‌ها:** پیاده‌سازی ماژولار با type hints، تست‌های unit و در صورت نیاز integration، README شامل نصب و نمونه اجرا، تحلیل trade-off و محدودیت‌ها.

### PY-160 — Time-Series Anomaly Detector
- **حوزه:** Data Science | **سطح:** Advanced | **نوع:** Project
- **هدف و دامنه:** آشکارساز ناهنجاری baseline آماری با پنجره متحرک، روند، داده گمشده و threshold بساز.
- **معیار پذیرش:** از leakage آینده جلوگیری؛ precision/recall روی داده مصنوعی ارزیابی شود.
- **تحویل‌دادنی‌ها:** پیاده‌سازی ماژولار با type hints، تست‌های unit و در صورت نیاز integration، README شامل نصب و نمونه اجرا، تحلیل trade-off و محدودیت‌ها.

### PY-161 — Feature Store Miniature
- **حوزه:** Machine Learning | **سطح:** Advanced | **نوع:** Project
- **هدف و دامنه:** feature store کوچک با schema، versioning، زمان تولید و point-in-time lookup بساز.
- **معیار پذیرش:** leakage زمانی کنترل؛ schema drift شناسایی و تست شود.
- **تحویل‌دادنی‌ها:** پیاده‌سازی ماژولار با type hints، تست‌های unit و در صورت نیاز integration، README شامل نصب و نمونه اجرا، تحلیل trade-off و محدودیت‌ها.

### PY-162 — Model Evaluation Report Generator
- **حوزه:** Machine Learning | **سطح:** Advanced | **نوع:** Project
- **هدف و دامنه:** گزارش طبقه‌بندی با confusion matrix، precision/recall/F1 و تحلیل خطا تولید کن.
- **معیار پذیرش:** metricها با مرجع منطبق؛ کلاس ناموجود و عدم‌توازن گزارش شود.
- **تحویل‌دادنی‌ها:** پیاده‌سازی ماژولار با type hints، تست‌های unit و در صورت نیاز integration، README شامل نصب و نمونه اجرا، تحلیل trade-off و محدودیت‌ها.

### PY-163 — Reproducible Experiment Tracker
- **حوزه:** Machine Learning | **سطح:** Advanced | **نوع:** Project
- **هدف و دامنه:** پارامتر، seed، نسخه داده، metric و artifact هر آزمایش را با run ID ثبت و مقایسه کن.
- **معیار پذیرش:** اجرای آزمایش قابل بازسازی؛ artifact به run صحیح متصل باشد.
- **تحویل‌دادنی‌ها:** پیاده‌سازی ماژولار با type hints، تست‌های unit و در صورت نیاز integration، README شامل نصب و نمونه اجرا، تحلیل trade-off و محدودیت‌ها.

### PY-164 — Expression Parser with Pratt Parsing
- **حوزه:** Compiler Tooling | **سطح:** Expert | **نوع:** Exercise
- **هدف و دامنه:** parser عبارات با Pratt Parsing، precedence، associativity، lexer و AST بساز.
- **معیار پذیرش:** AST precedence صحیح؛ خطا line/column دقیق داشته باشد.
- **تحویل‌دادنی‌ها:** پیاده‌سازی ماژولار با type hints، تست‌های unit و در صورت نیاز integration، README شامل نصب و نمونه اجرا، تحلیل trade-off و محدودیت‌ها.

### PY-165 — Bytecode Virtual Machine
- **حوزه:** Compiler Tooling | **سطح:** Expert | **نوع:** Project
- **هدف و دامنه:** VM پشته‌ای آموزشی با instruction set، frame، jump، variable و runtime error بساز.
- **معیار پذیرش:** برنامه نمونه درست؛ stack underflow و opcode ناشناخته کنترل شوند.
- **تحویل‌دادنی‌ها:** پیاده‌سازی ماژولار با type hints، تست‌های unit و در صورت نیاز integration، README شامل نصب و نمونه اجرا، تحلیل trade-off و محدودیت‌ها.

### PY-166 — Static Linter for Dangerous Patterns
- **حوزه:** Developer Tools | **سطح:** Advanced | **نوع:** Project
- **هدف و دامنه:** linter مبتنی بر AST برای چند الگوی پرخطر با rule config و severity بساز؛ source را اجرا نکن.
- **معیار پذیرش:** مثبت/منفی تست؛ line و column گزارش؛ false-positive مستند.
- **تحویل‌دادنی‌ها:** پیاده‌سازی ماژولار با type hints، تست‌های unit و در صورت نیاز integration، README شامل نصب و نمونه اجرا، تحلیل trade-off و محدودیت‌ها.

### PY-167 — Import Dependency Visualizer
- **حوزه:** Developer Tools | **سطح:** Intermediate | **نوع:** Project
- **هدف و دامنه:** گراف import ماژول‌ها را با تشخیص چرخه و خروجی DOT/JSON تولید کن.
- **معیار پذیرش:** تحلیل بدون import کردن کد هدف؛ import نسبی/مطلق و خارجی تفکیک شوند.
- **تحویل‌دادنی‌ها:** پیاده‌سازی ماژولار با type hints، تست‌های unit و در صورت نیاز integration، README شامل نصب و نمونه اجرا، تحلیل trade-off و محدودیت‌ها.

### PY-168 — Typed CLI Scaffolder
- **حوزه:** Developer Tools | **سطح:** Intermediate | **نوع:** Project
- **هدف و دامنه:** generator اسکلت CLI با typing، argparse، logging و تست اولیه بساز.
- **معیار پذیرش:** خروجی lint/test پایه را بگذراند؛ فایل موجود بدون اجازه overwrite نشود.
- **تحویل‌دادنی‌ها:** پیاده‌سازی ماژولار با type hints، تست‌های unit و در صورت نیاز integration، README شامل نصب و نمونه اجرا، تحلیل trade-off و محدودیت‌ها.

### PY-169 — Local-First Knowledge Base
- **حوزه:** Capstone | **سطح:** Expert | **نوع:** Capstone
- **هدف و دامنه:** برنامه دانش محلی با یادداشت، جست‌وجو، tag، نسخه‌بندی، import/export و backup بساز.
- **معیار پذیرش:** بدون شبکه کار کند؛ backup قابل بازیابی؛ تست یکپارچه و مستند نصب.
- **تحویل‌دادنی‌ها:** پیاده‌سازی ماژولار با type hints، تست‌های unit و در صورت نیاز integration، README شامل نصب و نمونه اجرا، تحلیل trade-off و محدودیت‌ها.

### PY-170 — Observability Starter Platform
- **حوزه:** Capstone | **سطح:** Expert | **نوع:** Capstone
- **هدف و دامنه:** سرویس نمونه با structured logging، metrics، tracing، request ID و health/readiness بساز.
- **معیار پذیرش:** درخواست end-to-end قابل ردیابی؛ داده حساس redact؛ health اطلاعات محرمانه ندهد.
- **تحویل‌دادنی‌ها:** پیاده‌سازی ماژولار با type hints، تست‌های unit و در صورت نیاز integration، README شامل نصب و نمونه اجرا، تحلیل trade-off و محدودیت‌ها.

### PY-171 — Collaborative Task Board API
- **حوزه:** Capstone | **سطح:** Expert | **نوع:** Capstone
- **هدف و دامنه:** API چندکاربره task board با role، تاریخچه، pagination و optimistic concurrency بساز.
- **معیار پذیرش:** tenant isolation تست شود؛ update هم‌زمان conflict شفاف ایجاد کند.
- **تحویل‌دادنی‌ها:** پیاده‌سازی ماژولار با type hints، تست‌های unit و در صورت نیاز integration، README شامل نصب و نمونه اجرا، تحلیل trade-off و محدودیت‌ها.

### PY-172 — Offline Document Indexer
- **حوزه:** Capstone | **سطح:** Advanced | **نوع:** Capstone
- **هدف و دامنه:** indexer محلی فایل متنی با جست‌وجو، پردازش افزایشی، حذف فایل، encoding و ignore rules بساز.
- **معیار پذیرش:** تغییر فایل index را به‌روز؛ بدون شبکه جست‌وجو؛ فایل خراب کل پردازش را متوقف نکند.
- **تحویل‌دادنی‌ها:** پیاده‌سازی ماژولار با type hints، تست‌های unit و در صورت نیاز integration، README شامل نصب و نمونه اجرا، تحلیل trade-off و محدودیت‌ها.

### PY-173 — Python Service Reliability Challenge
- **حوزه:** Capstone | **سطح:** Expert | **نوع:** Capstone
- **هدف و دامنه:** سرویس کوچک با SLO، load test، timeout، retry budget، graceful shutdown، metrics و runbook تحویل بده.
- **معیار پذیرش:** SLO با بار تعریف‌شده سنجیده؛ failure injection و بازیابی تکرارپذیر باشد.
- **تحویل‌دادنی‌ها:** پیاده‌سازی ماژولار با type hints، تست‌های unit و در صورت نیاز integration، README شامل نصب و نمونه اجرا، تحلیل trade-off و محدودیت‌ها.


## قواعد تکمیل
1. هیچ موردی صرفاً با نوشتن کد happy-path تکمیل‌شده محسوب نمی‌شود.
2. تست مرزی، خطا، ورودی نامعتبر و رفتار هم‌زمانی (در موارد مرتبط) اجباری است.
3. benchmark فقط پس از اجرای واقعی و ثبت محیط و روش قابل گزارش است.
4. داده محرمانه، کلید خصوصی یا گذرواژه نباید در مخزن یا log قرار گیرد.
5. راه‌حل‌ها باید با ساختار فعلی مخزن، سبک نام‌گذاری و ماتریس نسخه‌های Python آن سازگار شوند.

## English summary
Fifty new challenge specifications (PY-124–PY-173) cover algorithms, architecture, concurrency, networking, distributed systems, databases, defensive security, testing, data science, machine learning, developer tooling, and capstone engineering. These are specifications, not completed implementations; reference solutions and automated tests must be added and verified before marking them complete.

## Русское резюме
Добавлено 50 спецификаций заданий и проектов PY-124–PY-173: алгоритмы, архитектура, конкурентность, сети, распределённые системы, базы данных, защитная безопасность, тестирование, анализ данных, машинное обучение и инструменты разработчика. Это спецификации, а не готовые реализации; эталонный код и автоматические тесты необходимо добавить и проверить отдельно.
