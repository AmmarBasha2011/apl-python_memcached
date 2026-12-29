Last updated: 2026-12-04

# مكتبة python_memcached للغة APL

مكتبة memcache للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `memcache`.

## التثبيت

```
عمار مكتبة تحميل python_memcached
```

أو من داخل مشروعك:

```apl
استورد memcache
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `memcache`، فلازم تكون متسطبة:

```
pip install python-memcached
```

## الكلمات اللي بتضيفها

**31 عنصراً عربياً** (الدوال: 29، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ميمكاتش_كلينت` | `memcache.Client` | دالة |
| `ميمكاتش_كلينت_أضف` | `memcache.Client.add` | دالة |
| `ميمكاتش_كلينت_ألحق` | `memcache.Client.append` | دالة |
| `ميمكاتش_كلينت_احذف` | `memcache.Client.delete` | دالة |
| `ميمكاتش_كلينت_احذف_مولتي` | `memcache.Client.delete_multi` | دالة |
| `ميمكاتش_كلينت_بريبيند` | `memcache.Client.prepend` | دالة |
| `ميمكاتش_كلينت_تاوتش` | `memcache.Client.touch` | دالة |
| `ميمكاتش_كلينت_تشيك_مفتاح` | `memcache.Client.check_key` | دالة |
| `ميمكاتش_كلينت_جلب` | `memcache.Client.get` | دالة |
| `ميمكاتش_كلينت_جلب_إحصاءات` | `memcache.Client.get_stats` | دالة |
| `ميمكاتش_كلينت_جلب_سلاب_إحصاءات` | `memcache.Client.get_slab_stats` | دالة |
| `ميمكاتش_كلينت_جلب_سلابس` | `memcache.Client.get_slabs` | دالة |
| `ميمكاتش_كلينت_جلب_مولتي` | `memcache.Client.get_multi` | دالة |
| `ميمكاتش_كلينت_جيتس` | `memcache.Client.gets` | دالة |
| `ميمكاتش_كلينت_ديبوجلوج` | `memcache.Client.debuglog` | دالة |
| `ميمكاتش_كلينت_ديسكونيكت_كل` | `memcache.Client.disconnect_all` | دالة |
| `ميمكاتش_كلينت_ديكر` | `memcache.Client.decr` | دالة |
| `ميمكاتش_كلينت_ريبلاك` | `memcache.Client.replace` | دالة |
| `ميمكاتش_كلينت_ريسيت_كاس` | `memcache.Client.reset_cas` | دالة |
| `ميمكاتش_كلينت_ضبط` | `memcache.Client.set` | دالة |
| `ميمكاتش_كلينت_ضبط_سيرفيرس` | `memcache.Client.set_servers` | دالة |
| `ميمكاتش_كلينت_ضبط_مولتي` | `memcache.Client.set_multi` | دالة |
| `ميمكاتش_كلينت_فلوش_كل` | `memcache.Client.flush_all` | دالة |
| `ميمكاتش_كلينت_فورجيت_ديد_هوستس` | `memcache.Client.forget_dead_hosts` | دالة |
| `ميمكاتش_كلينت_كاس` | `memcache.Client.cas` | دالة |
| `ميمكاتش_كلينت_كويت_كل` | `memcache.Client.quit_all` | دالة |
| `ميمكاتش_كلينت_ينكر` | `memcache.Client.incr` | دالة |
| `ميمكاتش_كميمكاتش_هاش` | `memcache.cmemcache_hash` | دالة |
| `ميمكاتش_وس_ولد_سيرفير_هاش_فونكتيون` | `memcache.useOldServerHashFunction` | دالة |
| `ميمكاتش_سيرفير_MAX_KEY_طول` | `memcache.SERVER_MAX_KEY_LENGTH` | ثابت |
| `ميمكاتش_سيرفير_MAX_VALUE_طول` | `memcache.SERVER_MAX_VALUE_LENGTH` | ثابت |
