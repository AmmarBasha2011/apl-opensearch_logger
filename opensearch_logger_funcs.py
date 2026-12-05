"""مولّد تلقائياً — مكتبة opensearch_logger لـ APL.

مكتبة opensearch_logger للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية opensearch_logger، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

OPENSEARCH_LOGGER_FUNCS = {
    "وبينسيرتش_لوجير_سيرياليزيرس_افتح_سيرتش_لوجير_سيرياليزير": "opensearch_logger.serializers.OpenSearchLoggerSerializer",
    "وبينسيرتش_لوجير_سيرياليزيرس_افتح_سيرتش_لوجير_سيرياليزير_افتراضي": "opensearch_logger.serializers.OpenSearchLoggerSerializer.default",
    "وبينسيرتش_لوجير_هاندليرس_افتح_سيرتش_هاندلير": "opensearch_logger.handlers.OpenSearchHandler",
    "وبينسيرتش_لوجير_هاندليرس_افتح_سيرتش_هاندلير_أغلق": "opensearch_logger.handlers.OpenSearchHandler.close",
    "وبينسيرتش_لوجير_هاندليرس_افتح_سيرتش_هاندلير_تيست_وبينسيرتش_كونيكتيون": "opensearch_logger.handlers.OpenSearchHandler.test_opensearch_connection",
    "وبينسيرتش_لوجير_هاندليرس_افتح_سيرتش_هاندلير_فلوش": "opensearch_logger.handlers.OpenSearchHandler.flush",
    "وبينسيرتش_لوجير_هاندليرس_افتح_سيرتش_هاندلير_يميت": "opensearch_logger.handlers.OpenSearchHandler.emit",
    "وبينسيرتش_لوجير_هاندليرس_دوّر_فريكوينسي": "opensearch_logger.handlers.RotateFrequency",
}

OPENSEARCH_LOGGER_CONSTS = {
}

IMPORT_MODULES = ['opensearch_logger', 'opensearch_logger.handlers', 'opensearch_logger.serializers']
IMPORT_CHECK = r"(?<![\w.])(?:opensearch_logger)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

OPENSEARCH_LOGGER_HELP = [
    "# opensearch_logger - مكتبة opensearch_logger للغة APL",
]

_OPENSEARCH_LOGGER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _opensearch_logger_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in OPENSEARCH_LOGGER_CONSTS:
        return OPENSEARCH_LOGGER_CONSTS[word]
    if word in OPENSEARCH_LOGGER_FUNCS:
        return OPENSEARCH_LOGGER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def OPENSEARCH_LOGGER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _OPENSEARCH_LOGGER_TOKEN.sub(_opensearch_logger_replace, text)
