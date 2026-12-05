"""مولّد تلقائياً — مكتبة pockets لـ APL.

مكتبة pockets للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pockets، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

POCKETS_FUNCS = {
    "بوكيتس_تاريخ_ووقت_راوند_تاريخ_ووقت": "pockets.datetime.round_datetime",
    "بوكيتس_تاريخ_ووقت_سيل_تاريخ_ووقت": "pockets.datetime.ceil_datetime",
    "بوكيتس_تاريخ_ووقت_فرق_زمني_إجمالي_ثوانٍ": "pockets.datetime.timedelta_total_seconds",
    "بوكيتس_تاريخ_ووقت_فلور_تاريخ_ووقت": "pockets.datetime.floor_datetime",
    "بوكيتس_تسجيل_اوتو_لوجير": "pockets.logging.AutoLogger",
    "بوكيتس_تسجيل_تراك": "pockets.logging.trace",
    "بوكيتس_تسجيل_سجل_يكسيبتيونس": "pockets.logging.log_exceptions",
    "بوكيتس_تسجيل_يجير_فورماتينج_ادابتير": "pockets.logging.EagerFormattingAdapter",
    "بوكيتس_تسجيل_يجير_فورماتينج_ادابتير_استثناء": "pockets.logging.EagerFormattingAdapter.exception",
    "بوكيتس_تسجيل_يجير_فورماتينج_ادابتير_تراك": "pockets.logging.EagerFormattingAdapter.trace",
    "بوكيتس_تسجيل_يجير_فورماتينج_ادابتير_خطأ": "pockets.logging.EagerFormattingAdapter.error",
    "بوكيتس_تسجيل_يجير_فورماتينج_ادابتير_ديبوج": "pockets.logging.EagerFormattingAdapter.debug",
    "بوكيتس_تسجيل_يجير_فورماتينج_ادابتير_سجل": "pockets.logging.EagerFormattingAdapter.log",
    "بوكيتس_تسجيل_يجير_فورماتينج_ادابتير_فاتال": "pockets.logging.EagerFormattingAdapter.fatal",
    "بوكيتس_تسجيل_يجير_فورماتينج_ادابتير_كريتيكال": "pockets.logging.EagerFormattingAdapter.critical",
    "بوكيتس_تسجيل_يجير_فورماتينج_ادابتير_معلومات": "pockets.logging.EagerFormattingAdapter.info",
    "بوكيتس_تسجيل_يجير_فورماتينج_ادابتير_وارن": "pockets.logging.EagerFormattingAdapter.warn",
    "بوكيتس_تسجيل_يجير_فورماتينج_ادابتير_وارنينج": "pockets.logging.EagerFormattingAdapter.warning",
    "بوكيتس_تسجيل_يندينت_مولتيلين_سجل_فورماتير": "pockets.logging.IndentMultilineLogFormatter",
    "بوكيتس_تسجيل_يندينت_مولتيلين_سجل_فورماتير_فورمات": "pockets.logging.IndentMultilineLogFormatter.format",
    "بوكيتس_ديكوراتورس_ارجمود": "pockets.decorators.argmod",
    "بوكيتس_ديكوراتورس_كلاسبروبيرتي": "pockets.decorators.classproperty",
    "بوكيتس_ديكوراتورس_كلاسبروبيرتي_جيتير": "pockets.decorators.classproperty.getter",
    "بوكيتس_ديكوراتورس_كلاسبروبيرتي_ديليتير": "pockets.decorators.classproperty.deleter",
    "بوكيتس_ديكوراتورس_كلاسبروبيرتي_سيتير": "pockets.decorators.classproperty.setter",
    "بوكيتس_ديكوراتورس_مخزّن_بروبيرتي": "pockets.decorators.cached_property",
    "بوكيتس_ديكوراتورس_مخزّن_كلاسبروبيرتي": "pockets.decorators.cached_classproperty",
    "بوكيتس_ديكوراتورس_مخزّن_كلاسبروبيرتي_جيتير": "pockets.decorators.cached_classproperty.getter",
    "بوكيتس_ديكوراتورس_مخزّن_كلاسبروبيرتي_ديليتير": "pockets.decorators.cached_classproperty.deleter",
    "بوكيتس_ديكوراتورس_مخزّن_كلاسبروبيرتي_سيتير": "pockets.decorators.cached_classproperty.setter",
    "بوكيتس_كوليكتيونس_جراوبيفي": "pockets.collections.groupify",
    "بوكيتس_كوليكتيونس_ريدابل_اربط": "pockets.collections.readable_join",
    "بوكيتس_كوليكتيونس_كيديفاولتديكت": "pockets.collections.keydefaultdict",
    "بوكيتس_كوليكتيونس_ليستيفي": "pockets.collections.listify",
    "بوكيتس_كوليكتيونس_مابيفي": "pockets.collections.mappify",
    "بوكيتس_كوليكتيونس_نيستيديفاولتديكت": "pockets.collections.nesteddefaultdict",
    "بوكيتس_كوليكتيونس_هل_ليستي": "pockets.collections.is_listy",
    "بوكيتس_كوليكتيونس_هل_مابي": "pockets.collections.is_mappy",
    "بوكيتس_كوليكتيونس_ونيكويفي": "pockets.collections.uniquify",
    "بوكيتس_نص_سبليتكابس": "pockets.string.splitcaps",
    "بوكيتس_نص_سبليتيفي": "pockets.string.splitify",
    "بوكيتس_نص_سلوجيفي": "pockets.string.sluggify",
    "بوكيتس_نص_فيلديفي": "pockets.string.fieldify",
    "بوكيتس_نص_كاميل": "pockets.string.camel",
    "بوكيتس_نص_ونفيلديفي": "pockets.string.unfieldify",
    "بوكيتس_نص_ونكاميل": "pockets.string.uncamel",
    "بوكيتس_نص_ونيكود_ميكسين": "pockets.string.UnicodeMixin",
    "بوكيتس_يتيراتورس_يتيربيك": "pockets.iterators.iterpeek",
    "بوكيتس_يتيراتورس_يتيربيك_اطّلع": "pockets.iterators.iterpeek.peek",
    "بوكيتس_يتيراتورس_يتيربيك_التالي": "pockets.iterators.iterpeek.next",
    "بوكيتس_يتيراتورس_يتيربيك_يملك_التالي": "pockets.iterators.iterpeek.has_next",
    "بوكيتس_يتيراتورس_يتيرمود": "pockets.iterators.itermod",
    "بوكيتس_ينسبيكت_ريسولف": "pockets.inspect.resolve",
    "بوكيتس_ينسبيكت_كوليكت_سوبكلاسيس": "pockets.inspect.collect_subclasses",
    "بوكيتس_ينسبيكت_كوليكت_سوبيركلاس_اتر_ناميس": "pockets.inspect.collect_superclass_attr_names",
    "بوكيتس_ينسبيكت_كوليكت_سوبيركلاسيس": "pockets.inspect.collect_superclasses",
    "بوكيتس_ينسبيكت_هل_بيانات": "pockets.inspect.is_data",
    "بوكيتس_ينسبيكت_هويست_سوبمودوليس": "pockets.inspect.hoist_submodules",
    "بوكيتس_ينسبيكت_ونوراب": "pockets.inspect.unwrap",
    "بوكيتس_ينسبيكت_يمبورت_ستار": "pockets.inspect.import_star",
    "بوكيتس_ينسبيكت_يمبورت_سوبمودوليس": "pockets.inspect.import_submodules",
}

POCKETS_CONSTS = {
    "بوكيتس_تسجيل_TRACE": "pockets.logging.TRACE",
    "بوكيتس_نص_RE_FLAGS": "pockets.string.RE_FLAGS",
}

IMPORT_MODULES = ['pockets', 'pockets.collections', 'pockets.datetime', 'pockets.decorators', 'pockets.inspect', 'pockets.iterators', 'pockets.logging', 'pockets.string']
IMPORT_CHECK = r"(?<![\w.])(?:pockets)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

POCKETS_HELP = [
    "# pockets - مكتبة pockets للغة APL",
]

_POCKETS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pockets_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in POCKETS_CONSTS:
        return POCKETS_CONSTS[word]
    if word in POCKETS_FUNCS:
        return POCKETS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def POCKETS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _POCKETS_TOKEN.sub(_pockets_replace, text)
