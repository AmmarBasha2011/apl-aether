"""مولّد تلقائياً — مكتبة aether لـ APL.

مكتبة aether للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية aether، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AETHER_FUNCS = {
    "إيثر_اساري": "aether.asarray",
    "إيثر_انسخ": "aether.copy",
    "إيثر_بينيد": "aether.pinned",
    "إيثر_زيروس": "aether.zeros",
    "إيثر_زيروس_ليك": "aether.zeros_like",
    "إيثر_فت_بلان": "aether.fft.plan",
    "إيثر_فت_رفت": "aether.fft.rfft",
    "إيثر_فت_رفتن": "aether.fft.rfftn",
    "إيثر_فت_فت": "aether.fft.fft",
    "إيثر_فت_فتن": "aether.fft.fftn",
    "إيثر_فت_ونافيلابل": "aether.FftUnavailable",
    "إيثر_فت_يرفت": "aether.fft.irfft",
    "إيثر_فت_يرفتن": "aether.fft.irfftn",
    "إيثر_فت_يفت": "aether.fft.ifft",
    "إيثر_فت_يفتن": "aether.fft.ifftn",
    "إيثر_فروم_دلباك": "aether.from_dlpack",
    "إيثر_فول": "aether.full",
    "إيثر_كودا_ونافيلابل": "aether.CudaUnavailable",
    "إيثر_يمبتي": "aether.empty",
    "إيثر_يمبتي_ليك": "aether.empty_like",
}

AETHER_CONSTS = {
}

IMPORT_MODULES = ['aether', 'aether.fft']
IMPORT_CHECK = r"(?<![\w.])(?:aether)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AETHER_HELP = [
    "# aether - مكتبة aether للغة APL",
]

_AETHER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _aether_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AETHER_CONSTS:
        return AETHER_CONSTS[word]
    if word in AETHER_FUNCS:
        return AETHER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AETHER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AETHER_TOKEN.sub(_aether_replace, text)
