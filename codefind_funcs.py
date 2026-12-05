"""مولّد تلقائياً — مكتبة codefind لـ APL.

مكتبة codefind للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية codefind، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CODEFIND_FUNCS = {
    "كوديفيند_ريجيستري_كود_ريجيستري": "codefind.registry.CodeRegistry",
    "كوديفيند_ريجيستري_كود_ريجيستري_اسيميلات": "codefind.registry.CodeRegistry.assimilate",
    "كوديفيند_ريجيستري_كود_ريجيستري_جد_كود": "codefind.registry.CodeRegistry.find_code",
    "كوديفيند_ريجيستري_كود_ريجيستري_جلب_فونكتيونس": "codefind.registry.CodeRegistry.get_functions",
    "كوديفيند_ريجيستري_كود_ريجيستري_حدّث_ذاكرة_مؤقتة_ينتري": "codefind.registry.CodeRegistry.update_cache_entry",
    "كوديفيند_ريجيستري_كود_ريجيستري_سيتوب": "codefind.registry.CodeRegistry.setup",
    "كوديفيند_ريجيستري_كود_ريجيستري_كوليكت_كل": "codefind.registry.CodeRegistry.collect_all",
    "كوديفيند_ريجيستري_كود_ريجيستري_كونفورم": "codefind.registry.CodeRegistry.conform",
    "كوديفيند_ريجيستري_كونفورم_استثناء": "codefind.registry.ConformException",
}

CODEFIND_CONSTS = {
    "كوديفيند_ريجيستري_MAX_TIME": "codefind.registry.MAX_TIME",
}

IMPORT_MODULES = ['codefind', 'codefind.registry']
IMPORT_CHECK = r"(?<![\w.])(?:codefind)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CODEFIND_HELP = [
    "# codefind - مكتبة codefind للغة APL",
]

_CODEFIND_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _codefind_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CODEFIND_CONSTS:
        return CODEFIND_CONSTS[word]
    if word in CODEFIND_FUNCS:
        return CODEFIND_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CODEFIND_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CODEFIND_TOKEN.sub(_codefind_replace, text)
