"""مولّد تلقائياً — مكتبة arro3_compute لـ APL.

مكتبة arro3 للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية arro3، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ARRO3_COMPUTE_FUNCS = {
    "ارو_3_كور_أنواع_ارو_اري_يكسبورتابل": "arro3.core.types.ArrowArrayExportable",
    "ارو_3_كور_أنواع_ارو_تدفق_يكسبورتابل": "arro3.core.types.ArrowStreamExportable",
    "ارو_3_كور_أنواع_ارو_ستشيما_يكسبورتابل": "arro3.core.types.ArrowSchemaExportable",
    "ارو_3_كومبوت_ينومس_تاريخ_جزء": "arro3.compute.enums.DatePart",
    "ارو_3_كومبوت_ينومس_نص_ينوم": "arro3.compute.enums.StrEnum",
}

ARRO3_COMPUTE_CONSTS = {
    "ارو_3_كور_أنواع_TYPE_تشيكينج": "arro3.core.types.TYPE_CHECKING",
}

IMPORT_MODULES = ['arro3', 'arro3.compute.enums', 'arro3.core.types']
IMPORT_CHECK = r"(?<![\w.])(?:arro3)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ARRO3_COMPUTE_HELP = [
    "# arro3_compute - مكتبة arro3 للغة APL",
]

_ARRO3_COMPUTE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _arro3_compute_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ARRO3_COMPUTE_CONSTS:
        return ARRO3_COMPUTE_CONSTS[word]
    if word in ARRO3_COMPUTE_FUNCS:
        return ARRO3_COMPUTE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ARRO3_COMPUTE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ARRO3_COMPUTE_TOKEN.sub(_arro3_compute_replace, text)
