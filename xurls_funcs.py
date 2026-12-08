"""مولّد تلقائياً — مكتبة xurls لـ APL.

مكتبة xurls للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية xurls، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

XURLS_FUNCS = {
    "كسورلس_ورل_ورل": "xurls.url.Url",
    "كسورلس_ورل_ورل_ألحق_كويري": "xurls.url.Url.append_query",
    "كسورلس_ورل_ورل_ألحق_مسار": "xurls.url.Url.append_path",
    "كسورلس_ورل_ورل_ألحق_ميتاداتا": "xurls.url.Url.append_metadata",
    "كسورلس_ورل_ورل_ألحق_ميثودس": "xurls.url.Url.append_methods",
    "كسورلس_ورل_ورل_ألحق_ورل": "xurls.url.Url.append_url",
    "كسورلس_ورل_ورل_انسخ": "xurls.url.Url.copy",
    "كسورلس_ورل_ورل_انسخ_موتابل": "xurls.url.Url.copy_mutable",
    "كسورلس_ورل_ورل_ضبط_سينجولار": "xurls.url.Url.set_singular",
    "كسورلس_ورل_ورل_ضبط_فورماتينج_خيارات": "xurls.url.Url.set_formatting_options",
    "كسورلس_ورل_ورل_ضبط_ميثودس": "xurls.url.Url.set_methods",
    "كسورلس_ورل_ورل_فورمات": "xurls.url.Url.format",
    "كسورلس_ورل_ورل_فورماتينج_خيارات": "xurls.url.UrlFormattingOptions",
    "كسورلس_ورل_ورل_كويري_أضف": "xurls.url.Url.query_add",
    "كسورلس_ورل_ورل_كويري_احذف": "xurls.url.Url.query_remove",
    "كسورلس_ورل_ورل_كويري_قيمة": "xurls.url.Url.query_value",
    "كسورلس_ورل_ورل_كويري_يد_يف_سينجولار": "xurls.url.Url.query_id_if_singular",
    "كسورلس_ورل_ورل_ميثودس_أضف": "xurls.url.Url.methods_add",
    "كسورلس_ورل_ورل_ميثودس_احذف": "xurls.url.Url.methods_remove",
    "كسورلس_ورل_ورل_ميثودس_هاف_واحد_ين": "xurls.url.Url.methods_have_one_in",
    "كسورلس_ورل_ورل_ميثودس_يحتوي": "xurls.url.Url.methods_contain",
    "كسورلس_ورل_ورل_هل_فاليد": "xurls.url.Url.is_valid",
    "كسورلس_ورل_ورل_ورل": "xurls.url.Url.url",
    "كسورلس_ورل_ورل_ينسور_ورل": "xurls.url.Url.ensure_url",
}

XURLS_CONSTS = {
}

IMPORT_MODULES = ['xurls', 'xurls.url']
IMPORT_CHECK = r"(?<![\w.])(?:xurls)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

XURLS_HELP = [
    "# xurls - مكتبة xurls للغة APL",
]

_XURLS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _xurls_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in XURLS_CONSTS:
        return XURLS_CONSTS[word]
    if word in XURLS_FUNCS:
        return XURLS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def XURLS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _XURLS_TOKEN.sub(_xurls_replace, text)
