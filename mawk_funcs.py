"""مولّد تلقائياً — مكتبة mawk لـ APL.

مكتبة mawk للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mawk، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MAWK_FUNCS = {
    "ماوك_دائماً": "mawk.always",
    "ماوك_رول_ضبط": "mawk.RuleSet",
    "ماوك_رول_ضبط_شغّل": "mawk.RuleSet.run",
    "ماوك_رول_ضبط_عند_بداية": "mawk.RuleSet.on_begin",
    "ماوك_رول_ضبط_عند_يوف": "mawk.RuleSet.on_eof",
    "ماوك_رول_ضبط_قائمة_روليس": "mawk.RuleSet.list_rules",
    "ماوك_شغّل": "mawk.run",
    "ماوك_طابق_صفّي": "mawk.match_filter",
    "ماوك_عند_طابق": "mawk.on_match",
}

MAWK_CONSTS = {
}

IMPORT_MODULES = ['mawk']
IMPORT_CHECK = r"(?<![\w.])(?:mawk)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MAWK_HELP = [
    "# mawk - مكتبة mawk للغة APL",
]

_MAWK_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mawk_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MAWK_CONSTS:
        return MAWK_CONSTS[word]
    if word in MAWK_FUNCS:
        return MAWK_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MAWK_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MAWK_TOKEN.sub(_mawk_replace, text)
