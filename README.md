# ترجمه‌ی مستندات پایتون به فارسی 🐍💛

[![discord](https://img.shields.io/badge/Telegram-python--docs--fa-00a5e0?style=for-the-badge&logo=telegram)](https://t.me/python_docs_farsi)
[![youtube](https://img.shields.io/badge/Youtube-Contribution--Guide-CD201F?style=for-the-badge&logo=Youtube)](https://www.youtube.com/watch?v=DH5c5ZutTCo)

## درباره‌ی پروژه

این پروژه گروهی از علاقه‌مندان به پایتون است که مستندات رسمی پایتون را به فارسی ترجمه می‌کنند. هدف این است که کاربرانی که تسلط کاملی به زبان انگلیسی ندارند نیز بتوانند با استفاده از راهنمایی‌های دقیق و به‌روز، اصول برنامه‌نویسی پایتون را به‌راحتی یاد بگیرند.

## مجوز

ترجمه‌ها مطابق [PEP 545](https://peps.python.org/pep-0545/) تحت مجوز [CC0 1.0 Universal](LICENSE) منتشر می‌شوند؛ یعنی در مالکیت عمومی (Public Domain) قرار دارند و می‌توانید بدون هیچ محدودیتی از آن‌ها استفاده، کپی و بازنشر کنید.

## راهنمای مشارکت
راهنمای کامل مشارکت به پروژه، از جمله نکات نگارشی و تایپوگرافی فارسی، در [CONTRIBUTING.md](CONTRIBUTING.md) آمده است.

### منابع پیشنهادی

پیش از شروع، حتماً نگاهی به این پرونده‌ها بیندازید:

- [CONTRIBUTING.md](CONTRIBUTING.md) — راهنمای کامل مشارکت: انواع ایشو، نکات نگارشی و تایپوگرافی فارسی، سطح رسمیت و لحن نوشتار، اندازه‌ی پول‌ریکوئست، فرایند بازبینی و تأیید پول‌ریکوئست، همگام‌سازی با نسخه‌های جدید پایتون (`scripts/update_python_version.py`)، پاک‌سازی رشته‌های `fuzzy` و نگهداری اعتبار مترجمان در سرآیند پرونده‌های `.po`.

- [واژه‌یاب](http://python.github.io/python-docs-fa/glossary-searcher) — ابزار جست‌وجوی واژگان تخصصی مستندات پایتون؛ هنگام ترجمه می‌توانید از آن برای یافتن معادل‌های فارسی ثبت‌شده و مشاهده‌ی نمونه‌های کاربرد واژگان در پیکره‌ی مستندات استفاده کنید.

- [TEAM.md](TEAM.md) — فهرست هماهنگ‌کننده‌ها، بازبین‌ها و مترجمان به‌همراه آمار مشارکت.

- [STATUS.md](STATUS.md) — جدول وضعیت ترجمه‌ی پرونده‌ها که به‌صورت خودکار به‌روزرسانی می‌شود.

- [ایشوی جامع](https://github.com/python/python-docs-fa/issues/83) — ایشوی جامع برای پیگیری کارهای پروژه. میتوانید با بررسی این لیست ایشویی را انتخاب کرده و به آن مشارکت کنید.

### شاخه‌های نسخه

ترجمه‌ها به‌ازای هر نسخه‌ی پایتون در یک شاخه‌ی جدا نگهداری می‌شوند. شاخه‌ی فعلی و پیش‌فرض، نسخه‌ی `3.15` است و پول‌ریکوئست‌ها باید روی همین شاخه باز شوند (برای مثال روی پرونده‌های `tutorial/`، `library/`، `c-api/` و غیره). هنگام انتشار نسخه‌ی جدید پایتون، هماهنگ‌کننده‌ها شاخه‌ی جدیدی ایجاد و ترجمه‌ها را به آن منتقل می‌کنند.

| شاخه | نسخه‌ی پایتون | پوشش ترجمه | وضعیت Lint | جزئیات ترجمه |
|:---:|:---:|:---:|:---:|:---:|
| [`3.15`](https://github.com/python/python-docs-fa/tree/3.15) (پیش‌فرض) | ![Python 3.15](https://img.shields.io/badge/Python-3.15-3776AB?logo=python&logoColor=white) | [![پوشش ترجمه‌ی 3.15](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/python/python-docs-fa/HEAD/.github/badges/coverage-3.15.json)](https://github.com/python/python-docs-fa/blob/3.15/STATUS.md) | [![Lint Check 3.15](https://github.com/python/python-docs-fa/actions/workflows/lint.yml/badge.svg?branch=3.15)](https://github.com/python/python-docs-fa/actions/workflows/lint.yml) | [STATUS.md](https://github.com/python/python-docs-fa/blob/3.15/STATUS.md) |
| [`3.14`](https://github.com/python/python-docs-fa/tree/3.14) | ![Python 3.14](https://img.shields.io/badge/Python-3.14-3776AB?logo=python&logoColor=white) | [![پوشش ترجمه‌ی 3.14](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/python/python-docs-fa/HEAD/.github/badges/coverage-3.14.json)](https://github.com/python/python-docs-fa/blob/3.14/STATUS.md) | [![Lint Check 3.14](https://github.com/python/python-docs-fa/actions/workflows/lint.yml/badge.svg?branch=3.14)](https://github.com/python/python-docs-fa/actions/workflows/lint.yml) | [STATUS.md](https://github.com/python/python-docs-fa/blob/3.14/STATUS.md) |

## ارتباط و هماهنگی

برای بحث، هماهنگی و به‌روزرسانی‌های مرتبط با ترجمه، می‌توانید از کانال‌های زیر استفاده کنید:

<ul dir="rtl">
    <li><a href="https://t.me/python_docs_farsi">گروه تلگرام ترجمه مستندات</a></li>
    <li>بخش <a href="https://github.com/python/python-docs-fa/issues">Issues</a> در این مخزن جهت گزارش مشکلات یا پیشنهادات؛ سه قالب موجود است: اشکال در واژه‌یاب، پیشنهاد تغییرات در ترجمه، اشکال در ترجمه.</li>
</ul>

تمام مشارکت‌کنندگان موظف‌اند از [آیین‌نامه‌ی رفتاری PSF](https://www.python.org/psf/conduct/) پیروی کنند.

***

با تشکر از همراهی شما در گسترش و بهبود مستندات پایتون به زبان فارسی!

<!-- STATS_START -->
### مشارکت‌های کاربران
![نمودار مشارکت‌های کاربران؛ sepehr-rs 41818، arman mohebali 14945، Revisto 3984، danialbehzadi 677، invincible627 358، khosro_o 63، ParhamF 41، Ariyan_Bolandi 37، mahdyaralipor 21، nikovinix7878 13](reports/contributor_stats_latest.png)
(به‌روزرسانی: 2026-10-23)
<!-- STATS_END -->
