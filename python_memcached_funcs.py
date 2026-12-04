"""مولّد تلقائياً — مكتبة python_memcached لـ APL.

مكتبة memcache للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية memcache، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTHON_MEMCACHED_FUNCS = {
    "ميمكاتش_كلينت": "memcache.Client",
    "ميمكاتش_كلينت_أضف": "memcache.Client.add",
    "ميمكاتش_كلينت_ألحق": "memcache.Client.append",
    "ميمكاتش_كلينت_احذف": "memcache.Client.delete",
    "ميمكاتش_كلينت_احذف_مولتي": "memcache.Client.delete_multi",
    "ميمكاتش_كلينت_بريبيند": "memcache.Client.prepend",
    "ميمكاتش_كلينت_تاوتش": "memcache.Client.touch",
    "ميمكاتش_كلينت_تشيك_مفتاح": "memcache.Client.check_key",
    "ميمكاتش_كلينت_جلب": "memcache.Client.get",
    "ميمكاتش_كلينت_جلب_إحصاءات": "memcache.Client.get_stats",
    "ميمكاتش_كلينت_جلب_سلاب_إحصاءات": "memcache.Client.get_slab_stats",
    "ميمكاتش_كلينت_جلب_سلابس": "memcache.Client.get_slabs",
    "ميمكاتش_كلينت_جلب_مولتي": "memcache.Client.get_multi",
    "ميمكاتش_كلينت_جيتس": "memcache.Client.gets",
    "ميمكاتش_كلينت_ديبوجلوج": "memcache.Client.debuglog",
    "ميمكاتش_كلينت_ديسكونيكت_كل": "memcache.Client.disconnect_all",
    "ميمكاتش_كلينت_ديكر": "memcache.Client.decr",
    "ميمكاتش_كلينت_ريبلاك": "memcache.Client.replace",
    "ميمكاتش_كلينت_ريسيت_كاس": "memcache.Client.reset_cas",
    "ميمكاتش_كلينت_ضبط": "memcache.Client.set",
    "ميمكاتش_كلينت_ضبط_سيرفيرس": "memcache.Client.set_servers",
    "ميمكاتش_كلينت_ضبط_مولتي": "memcache.Client.set_multi",
    "ميمكاتش_كلينت_فلوش_كل": "memcache.Client.flush_all",
    "ميمكاتش_كلينت_فورجيت_ديد_هوستس": "memcache.Client.forget_dead_hosts",
    "ميمكاتش_كلينت_كاس": "memcache.Client.cas",
    "ميمكاتش_كلينت_كويت_كل": "memcache.Client.quit_all",
    "ميمكاتش_كلينت_ينكر": "memcache.Client.incr",
    "ميمكاتش_كميمكاتش_هاش": "memcache.cmemcache_hash",
    "ميمكاتش_وس_ولد_سيرفير_هاش_فونكتيون": "memcache.useOldServerHashFunction",
}

PYTHON_MEMCACHED_CONSTS = {
    "ميمكاتش_سيرفير_MAX_KEY_طول": "memcache.SERVER_MAX_KEY_LENGTH",
    "ميمكاتش_سيرفير_MAX_VALUE_طول": "memcache.SERVER_MAX_VALUE_LENGTH",
}

IMPORT_MODULES = ['memcache']
IMPORT_CHECK = r"(?<![\w.])(?:memcache)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTHON_MEMCACHED_HELP = [
    "# python_memcached - مكتبة memcache للغة APL",
]

_PYTHON_MEMCACHED_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _python_memcached_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTHON_MEMCACHED_CONSTS:
        return PYTHON_MEMCACHED_CONSTS[word]
    if word in PYTHON_MEMCACHED_FUNCS:
        return PYTHON_MEMCACHED_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTHON_MEMCACHED_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTHON_MEMCACHED_TOKEN.sub(_python_memcached_replace, text)
