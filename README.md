# Bank IRRBB Stress Lab | آزمون فشار ریسک نرخ بهرهٔ بانک

[فارسی](#فارسی) · [English](#english)

## فارسی

این نوت‌بوک ژوپیتر **ریسک نرخ بهره در دفاتر بانکی (IRRBB)** را برای یک بانک فرضی با ۱۲۰ میلیون دلار دارایی بررسی می‌کند. کمیتهٔ مدیریت دارایی و بدهی بانک می‌خواهد ۱۵ میلیون دلار از اوراق هفت‌سالهٔ خزانه‌داری آمریکا را به سپرده‌گذاری نقدی یک‌ماهه منتقل کند. نوت‌بوک اثر این تصمیم را بر **ارزش اقتصادی حقوق صاحبان سهام (EVE)** و **درآمد خالص بهرهٔ ۱۲ماهه (NII)** اندازه می‌گیرد.

[مشاهدهٔ نوت‌بوک اجراشده](bank_irrbb_stress_lab.ipynb)

![مقایسهٔ تغییر ارزش اقتصادی و درآمد خالص بهره قبل و بعد از کوتاه‌کردن سررسید اوراق](assets/scenario_results.png)

### نتایج

| معیار | ترازنامهٔ اولیه | پس از کوتاه‌کردن سررسید اوراق |
| --- | ---: | ---: |
| ارزش اقتصادی در سناریوی پایه | ۱۸٫۱۲ میلیون دلار | ۱۸٫۱۲ میلیون دلار |
| بدترین تغییر ارزش اقتصادی در شش سناریو | ۴٫۱۷ میلیون دلار کاهش | ۲٫۷۹ میلیون دلار کاهش |
| درآمد خالص بهرهٔ ۱۲ماهه در سناریوی پایه | ۴٫۱۲۶ میلیون دلار | ۴٫۰۴۴ میلیون دلار |
| تغییر درآمد خالص بهرهٔ ۱۲ماهه با افزایش ۲ واحد درصدی نرخ‌ها | ۱۴۳ هزار دلار افزایش | ۴۱۸ هزار دلار افزایش |
| تغییر درآمد خالص بهرهٔ ۱۲ماهه با کاهش ۲ واحد درصدی نرخ‌ها | ۱۴۳ هزار دلار کاهش | ۴۱۸ هزار دلار کاهش |

در ترازنامهٔ اولیه، افزایش هم‌زمان نرخ‌ها به اندازهٔ ۲ واحد درصد، **ارزش اقتصادی را ۴٫۱۷ میلیون دلار کاهش می‌دهد** و هم‌زمان **درآمد خالص بهرهٔ سال اول را ۱۴۳ هزار دلار بالا می‌برد**. افزایش نرخ، ارزش فعلی دارایی‌های بلندمدت با نرخ ثابت را پایین می‌آورد. در افق یک‌ساله، نرخ بهرهٔ بخشی از دارایی‌ها سریع‌تر از هزینهٔ تأمین مالی تغییر می‌کند.

کوتاه‌کردن سررسید اوراق، بدترین زیان ارزش اقتصادی را **۳۳٪** کاهش می‌دهد و درآمد سالانهٔ سناریوی پایه را **۸۲٫۵ هزار دلار** کم می‌کند. پس از این تغییر، افزایش شیب منحنی بازده بیشترین زیان ارزش اقتصادی را ایجاد می‌کند و درآمد سال اول به کاهش نرخ‌ها حساس‌تر می‌شود. در ترازنامهٔ اولیه، اگر حدود **۳۹٫۸٪** از تغییر نرخ بازار به نرخ سپرده‌های بدون سررسید منتقل شود، افزایش نرخ دیگر درآمد خالص بهرهٔ سال اول را بالا نمی‌برد.

### روش و محدودهٔ تحلیل

- **دادهٔ بازار.** دادهٔ همراه پروژه از منحنی بازده اوراق خزانه‌داری آمریکا در ۲۷ نوامبر ۲۰۲۶ گرفته شده است. عامل‌های تنزیل از سررسید شش‌ماهه تا ده‌ساله با روش بوت‌استرپ و کوپن‌های شش‌ماهه محاسبه می‌شوند. برای سررسیدهای کوتاه‌تر، از تقریب معادل بازده اوراق استفاده شده است.
- **ارزش اقتصادی حقوق صاحبان سهام.** جریان‌های نقدی دارایی‌ها و بدهی‌ها با علامت مثبت و منفی و تحت شش سناریوی دلاری بازل تنزیل می‌شوند. زمان خروج سپرده‌های پایدار از فرض رفتاری مدل می‌آید.
- **درآمد خالص بهره.** درآمد و هزینهٔ بهره برای ۱۲ ماه با ترازنامهٔ ثابت، در سناریوی پایه و دو شوک موازی محاسبه می‌شود. نرخ هر ابزار پس از نخستین موعد بازتنظیم تغییر می‌کند. ابزارهایی که در این مدت سررسید می‌شوند با محصول مشابه جایگزین می‌شوند.
- **کنترل و تحلیل حساسیت.** اصل مبالغ با ترازنامه تطبیق داده می‌شود، قیمت اسمی اوراق از عامل‌های تنزیل بازسازی می‌شود و تغییر درآمد بهره با محاسبه‌ای مستقل بررسی می‌شود. نوت‌بوک اثر تغییر ضریب انتقال نرخ به سپرده و میانگین عمر سپرده‌های پایدار را هم نشان می‌دهد.

ترازنامه و فرض‌های رفتاری نمونه‌اند. نرخ اوراق و سپرده‌گذاری نقدی بر پایهٔ دادهٔ بازار تعیین شده‌اند. مدل از دامنه‌ها و شکل شوک‌های بازل ۲۰۲۶ استفاده می‌کند. طبقه‌بندی نظارتی جریان‌های نقدی، ریسک ناشی از تفاوت نرخ‌های مرجع، پیش‌پرداخت و برداشت زودهنگام، اختیارهای تعبیه‌شده و هزینهٔ واقعی معاملات خارج از محدودهٔ مدل‌اند. سند مشورتی نوامبر ۲۰۲۶ بازل زمینهٔ تحلیل حساسیت فرض‌های سپرده را توضیح می‌دهد.

### اجرای پروژه

با پایتون ۳٫۱۱ یا جدیدتر، این دستورها را از پوشهٔ اصلی پروژه اجرا کن.

```bash
python -m pip install -r requirements.txt
python -m notebook bank_irrbb_stress_lab.ipynb
```

همهٔ سلول‌ها را اجرا کن. داده داخل پروژه است و پس از نصب وابستگی‌ها برای اجرای تحلیل به اینترنت نیاز نیست. برای تحلیل یک تاریخ دیگر، یک فایل CSV تک‌تاریخی با همان ستون‌ها در پوشهٔ `data/` قرار بده و مقدار `DATA_PATH` را در نوت‌بوک عوض کن. نرخ پایهٔ اوراق و سپرده‌گذاری نقدی هم بر اساس منحنی جدید به‌روزرسانی می‌شود.

### آمادگی برای مصاحبه

**چرا ارزش اقتصادی افت می‌کند و درآمد بهره بالا می‌رود؟** ارزش اقتصادی، ارزش فعلی جریان‌های نقدی ترازنامهٔ فعلی در طول عمر ابزارهاست. درآمد خالص بهره فقط درآمد و هزینهٔ یک سال را می‌سنجد. با افزایش نرخ‌، ارزش فعلی دارایی‌های بلندمدت با نرخ ثابت بلافاصله افت می‌کند و دارایی‌های با نرخ شناور می‌توانند سریع‌تر از هزینهٔ تأمین مالی به نرخ جدید برسند.

**فرض‌های سپرده را چطور با دادهٔ واقعی اعتبارسنجی می‌کنی؟** ضریب انتقال نرخ را با نرخ‌های ماهانهٔ هر گروه از سپرده‌گذاران برآورد می‌کنم و خروج مانده را بر اساس رفتار حساب‌ها مدل می‌کنم. بعد، مدل را روی دوره‌های زمانی بعدی و در شرایط نرخ بهرهٔ متفاوت می‌سنجم. اگر دادهٔ تاریخی دامنهٔ فرض‌ها را به‌خوبی مشخص نکند، حساسیت نتایج به آن دامنه را گزارش می‌کنم.

**چطور تصمیم می‌گیری سررسید اوراق را کوتاه کنی؟** کاهش زیان ارزش اقتصادی را کنار افت درآمد پایه و حساسیت درآمد به کاهش نرخ می‌گذارم. در ترازنامهٔ واقعی، فاصلهٔ قیمت خرید و فروش، سود یا زیان تحقق‌یافته، محدودیت تأمین مالی و گزینه‌های پوشش ریسک هم وارد تصمیم می‌شوند.

**متن رزومه.** یک آزمون فشار بازتولیدپذیر برای ترازنامهٔ دلاری ۱۲۰ میلیون دلاری طراحی کردم که از دادهٔ خزانه‌داری آمریکا و شش شوک بازل استفاده می‌کند. اثر کوتاه‌کردن سررسید اوراق را بر کاهش ۳۳ درصدی بدترین زیان ارزش اقتصادی و تغییر درآمد بهره اندازه‌گیری کردم.

### منابع

- خزانه‌داری آمریکا، [دادهٔ روزانهٔ منحنی بازده در نوامبر ۲۰۲۶](https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?field_tdr_date_value_month=202611&type=daily_treasury_yield_curve).
- کمیتهٔ بازل، [چارچوب SRP31 اجرایی از ۱ ژانویهٔ ۲۰۲۶](https://www.bis.org/committees/bcbs/basel-framework/standard/srp/31/inforce/2026-01-01/published/2024-07-16)، بندهای ۳۱٫۹۰ تا ۳۱٫۹۳ و جدول ۲.
- کمیتهٔ بازل، [پیش‌نویس راهنمای تکمیلی ستون دوم، ۹ نوامبر ۲۰۲۶](https://www.bis.org/publications/interest-rate-risk-banking-book---additional-pillar-2-guidance).

## English

A Jupyter case study in **interest rate risk in the banking book (IRRBB)**.
A hypothetical bank has USD 120 million in assets. Its asset–liability committee
is considering moving USD 15 million from seven-year Treasuries into one-month
cash placements. The notebook measures what that does to the bank's economic
value and first-year net interest income.

[Open the executed notebook](bank_irrbb_stress_lab.ipynb)

[View the scenario comparison chart](assets/scenario_results.png)

### Findings

| Measure | Reference book | Shorter securities book |
| --- | ---: | ---: |
| EVE under base assumptions | USD 18.12m | USD 18.12m |
| Worst change in EVE, across six shocks | −USD 4.17m | −USD 2.79m |
| Base 12-month NII | USD 4.126m | USD 4.044m |
| 12-month NII change with a +200 bp shock | +USD 143k | +USD 418k |
| 12-month NII change with a −200 bp shock | −USD 143k | −USD 418k |

The **+200 bp** parallel shock lowers reference-book EVE by **USD 4.17m**
while increasing first-year earnings by **USD 143k**. The longer fixed-rate assets
lose present value on impact. Meanwhile, short-reset assets in the reference book
earn more before funding costs fully catch up.

Shortening the securities book reduces the worst EVE loss by **33%** at a
base-case annual income cost of **USD 82.5k**. The worst shock shifts to the
steepener. The change also makes first-year income more sensitive to falling rates. For the reference book, the earnings benefit
from a rate increase disappears once approximately **39.8%** of the market
rate change is passed through to non-maturity deposits.

### Methods and scope

- **Market data.** The bundled snapshot contains 27 November 2026 U.S. Treasury
  constant-maturity par yields. Semiannual par-coupon bootstrapping constructs
  discount factors from six months through ten years. Shorter tenors use a
  bond-equivalent approximation.
- **Economic value of equity.** Discount signed repricing cash flows under
  six 2026 BCBS USD scenarios. Assets enter positive and funding enters negative.
  The timing of core-deposit cash flows is an explicit behavioral assumption.
- **Net interest income.** Accrue twelve months on a static balance sheet under
  the baseline and both parallel shocks. Reprice after each instrument's first
  reset. Assume like-for-like replacement at maturities inside the horizon.
- **Checks.** Reconcile balance-sheet principal, recover par bond prices,
  check the shock shapes and independently reproduce the parallel NII changes.
  Sweep deposit beta and core deposit life to show sensitivity to uncalibrated inputs.

The balance sheet, product rates and assumptions are illustrative, with Treasury and
cash placement rates anchored to the snapshot. The 2026 Basel shock design is
implemented in a simplified valuation model. Supervisory slotting, option add-ons,
prepayment and withdrawal behavior, basis risk and actual trading costs are outside
the model's scope. The BCBS November 2026 additional Pillar 2 guidance is a consultation
and provides context for the deposit-model sensitivity work.

### Run locally

Run these commands from the repository root with Python 3.11 or newer.

```bash
python -m pip install -r requirements.txt
python -m notebook bank_irrbb_stress_lab.ipynb
```

Run all cells. The snapshot is bundled, so running the analysis requires no network
connection after installation. For another valuation date, put a one-date CSV with
the same columns in `data/` and change `DATA_PATH` in the notebook. Changing the curve
also updates the baseline coupon assumptions for Treasuries and new cash placements.

### Interview notes

**Why can EVE fall while NII rises?** EVE measures discounted repricing cash flows
over the life of the existing book. NII measures one year of accrual. A rate rise
reduces the present value of long fixed-rate assets immediately and can raise
short-horizon income when floating assets reprice faster than funding.

**How would you validate the deposit assumptions with bank data?** Estimate the price
pass-through on monthly segment-level rates and model balance runoff using observed
account behavior. Validate on later periods and across different rate regimes.
Report sensitivity when the history does not identify the range reliably.

**How would you decide whether to shorten the book?** Compare the EVE loss avoided,
base earnings traded away, and NII sensitivity under rate cuts. For a real position,
include bid/ask, realized gains or losses, funding constraints and hedge alternatives.

**Résumé bullet.** Built a reproducible USD banking-book stress test using Treasury
yield data and six Basel IRRBB shocks. Quantified a 33% reduction in modeled worst-case
EVE loss and the resulting earnings trade-off on a simulated USD 120m balance sheet.

### Sources

- U.S. Treasury, [Daily Treasury Par Yield Curve Rates for November 2026](https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?field_tdr_date_value_month=202611&type=daily_treasury_yield_curve).
- BCBS, [Basel Framework SRP31 effective 1 January 2026](https://www.bis.org/committees/bcbs/basel-framework/standard/srp/31/inforce/2026-01-01/published/2024-07-16), paragraphs 31.90–31.93 and Table 2.
- BCBS, [Proposed additional Pillar 2 guidance, 9 November 2026](https://www.bis.org/publications/interest-rate-risk-banking-book---additional-pillar-2-guidance).
