"""مولّد تلقائياً — مكتبة flake8_import_order لـ APL.

مكتبة flake8_import_order للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية flake8_import_order، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FLAKE8_IMPORT_ORDER_FUNCS = {
    "فلاك_8_يمبورت_وردير_تشيكير_بارس_فاصلة_سيباراتيد_قائمة": "flake8_import_order.checker.parse_comma_separated_list",
    "فلاك_8_يمبورت_وردير_تشيكير_يمبورت_وردير_تشيكير": "flake8_import_order.checker.ImportOrderChecker",
    "فلاك_8_يمبورت_وردير_تشيكير_يمبورت_وردير_تشيكير_تشيك_وردير": "flake8_import_order.checker.ImportOrderChecker.check_order",
    "فلاك_8_يمبورت_وردير_تشيكير_يمبورت_وردير_تشيكير_حمّل_ملف": "flake8_import_order.checker.ImportOrderChecker.load_file",
    "فلاك_8_يمبورت_وردير_تشيكير_يمبورت_وردير_تشيكير_خطأ": "flake8_import_order.checker.ImportOrderChecker.error",
    "فلاك_8_يمبورت_وردير_تشيكير_يمبورت_وردير_تشيكير_خطأ_هل_يجنوريد": "flake8_import_order.checker.ImportOrderChecker.error_is_ignored",
    "فلاك_8_يمبورت_وردير_جديد_سطر": "flake8_import_order.NewLine",
    "فلاك_8_يمبورت_وردير_جلب_باكاج_ناميس": "flake8_import_order.get_package_names",
    "فلاك_8_يمبورت_وردير_روت_باكاج_اسم": "flake8_import_order.root_package_name",
    "فلاك_8_يمبورت_وردير_ستيليس_I_رتّب": "flake8_import_order.styles.ISort",
    "فلاك_8_يمبورت_وردير_ستيليس_I_رتّب_اسم_مفتاح": "flake8_import_order.styles.ISort.name_key",
    "فلاك_8_يمبورت_وردير_ستيليس_I_رتّب_مرتب_ناميس": "flake8_import_order.styles.ISort.sorted_names",
    "فلاك_8_يمبورت_وردير_ستيليس_PEP8": "flake8_import_order.styles.PEP8",
    "فلاك_8_يمبورت_وردير_ستيليس_اب_نيكسوس": "flake8_import_order.styles.AppNexus",
    "فلاك_8_يمبورت_وردير_ستيليس_بي_تشارم": "flake8_import_order.styles.PyCharm",
    "فلاك_8_يمبورت_وردير_ستيليس_بي_تشارم_مرتب_ناميس": "flake8_import_order.styles.PyCharm.sorted_names",
    "فلاك_8_يمبورت_وردير_ستيليس_بي_تشارم_يمبورت_مفتاح": "flake8_import_order.styles.PyCharm.import_key",
    "فلاك_8_يمبورت_وردير_ستيليس_جوجل": "flake8_import_order.styles.Google",
    "فلاك_8_يمبورت_وردير_ستيليس_جوجل_اسم_مفتاح": "flake8_import_order.styles.Google.name_key",
    "فلاك_8_يمبورت_وردير_ستيليس_جوجل_مرتب_ناميس": "flake8_import_order.styles.Google.sorted_names",
    "فلاك_8_يمبورت_وردير_ستيليس_جوجل_يمبورت_مفتاح": "flake8_import_order.styles.Google.import_key",
    "فلاك_8_يمبورت_وردير_ستيليس_خطأ": "flake8_import_order.styles.Error",
    "فلاك_8_يمبورت_وردير_ستيليس_ستيل": "flake8_import_order.styles.Style",
    "فلاك_8_يمبورت_وردير_ستيليس_ستيل_تشيك": "flake8_import_order.styles.Style.check",
    "فلاك_8_يمبورت_وردير_ستيليس_ستيل_سام_سيكتيون": "flake8_import_order.styles.Style.same_section",
    "فلاك_8_يمبورت_وردير_ستيليس_ستيل_مرتب_ناميس": "flake8_import_order.styles.Style.sorted_names",
    "فلاك_8_يمبورت_وردير_ستيليس_ستيل_يمبورت_مفتاح": "flake8_import_order.styles.Style.import_key",
    "فلاك_8_يمبورت_وردير_ستيليس_سماركيتس": "flake8_import_order.styles.Smarkets",
    "فلاك_8_يمبورت_وردير_ستيليس_سماركيتس_اسم_مفتاح": "flake8_import_order.styles.Smarkets.name_key",
    "فلاك_8_يمبورت_وردير_ستيليس_سماركيتس_مرتب_ناميس": "flake8_import_order.styles.Smarkets.sorted_names",
    "فلاك_8_يمبورت_وردير_ستيليس_سماركيتس_يمبورت_مفتاح": "flake8_import_order.styles.Smarkets.import_key",
    "فلاك_8_يمبورت_وردير_ستيليس_قائمة_ينتري_بوينتس": "flake8_import_order.styles.list_entry_points",
    "فلاك_8_يمبورت_وردير_ستيليس_كريبتوجرافي": "flake8_import_order.styles.Cryptography",
    "فلاك_8_يمبورت_وردير_ستيليس_كريبتوجرافي_سام_سيكتيون": "flake8_import_order.styles.Cryptography.same_section",
    "فلاك_8_يمبورت_وردير_ستيليس_كريبتوجرافي_مرتب_ناميس": "flake8_import_order.styles.Cryptography.sorted_names",
    "فلاك_8_يمبورت_وردير_ستيليس_كريبتوجرافي_يمبورت_مفتاح": "flake8_import_order.styles.Cryptography.import_key",
    "فلاك_8_يمبورت_وردير_ستيليس_لوكوب_ينتري_بوينت": "flake8_import_order.styles.lookup_entry_point",
    "فلاك_8_يمبورت_وردير_ستيليس_يديتيد": "flake8_import_order.styles.Edited",
    "فلاك_8_يمبورت_وردير_ستيليس_يديتيد_سام_سيكتيون": "flake8_import_order.styles.Edited.same_section",
    "فلاك_8_يمبورت_وردير_فلاك_8_لينتير_ريجيستير_وبت": "flake8_import_order.flake8_linter.register_opt",
    "فلاك_8_يمبورت_وردير_فلاك_8_لينتير_لينتير": "flake8_import_order.flake8_linter.Linter",
    "فلاك_8_يمبورت_وردير_فلاك_8_لينتير_لينتير_أضف_خيارات": "flake8_import_order.flake8_linter.Linter.add_options",
    "فلاك_8_يمبورت_وردير_فلاك_8_لينتير_لينتير_بارس_خيارات": "flake8_import_order.flake8_linter.Linter.parse_options",
    "فلاك_8_يمبورت_وردير_فلاك_8_لينتير_لينتير_خطأ": "flake8_import_order.flake8_linter.Linter.error",
    "فلاك_8_يمبورت_وردير_فلاك_8_لينتير_لينتير_شغّل": "flake8_import_order.flake8_linter.Linter.run",
    "فلاك_8_يمبورت_وردير_فلاك_8_لينتير_لينتير_قائمة_افيلابل_ستيليس": "flake8_import_order.flake8_linter.Linter.list_available_styles",
    "فلاك_8_يمبورت_وردير_كلاسيفيد_يمبورت": "flake8_import_order.ClassifiedImport",
    "فلاك_8_يمبورت_وردير_يمبورت_فيسيتور": "flake8_import_order.ImportVisitor",
    "فلاك_8_يمبورت_وردير_يمبورت_فيسيتور_جينيريك_فيسيت": "flake8_import_order.ImportVisitor.generic_visit",
    "فلاك_8_يمبورت_وردير_يمبورت_فيسيتور_فيسيت_يمبورت": "flake8_import_order.ImportVisitor.visit_Import",
    "فلاك_8_يمبورت_وردير_يمبورت_فيسيتور_فيسيت_يمبورت_فروم": "flake8_import_order.ImportVisitor.visit_ImportFrom",
    "فلاك_8_يمبورت_وردير_يمبورت_نوع": "flake8_import_order.ImportType",
}

FLAKE8_IMPORT_ORDER_CONSTS = {
    "فلاك_8_يمبورت_وردير_افتراضي_يمبورت_ORDER_STYLE": "flake8_import_order.DEFAULT_IMPORT_ORDER_STYLE",
    "فلاك_8_يمبورت_وردير_تشيكير_افتراضي_يمبورت_ORDER_STYLE": "flake8_import_order.checker.DEFAULT_IMPORT_ORDER_STYLE",
    "فلاك_8_يمبورت_وردير_فلاك_8_لينتير_افتراضي_يمبورت_ORDER_STYLE": "flake8_import_order.flake8_linter.DEFAULT_IMPORT_ORDER_STYLE",
    "فلاك_8_يمبورت_وردير_يمبورت_نوع_MIXED": "flake8_import_order.ImportType.MIXED",
    "فلاك_8_يمبورت_وردير_يمبورت_نوع_THIRD_PARTY": "flake8_import_order.ImportType.THIRD_PARTY",
    "فلاك_8_يمبورت_وردير_يمبورت_نوع_ابليكاتيون": "flake8_import_order.ImportType.APPLICATION",
    "فلاك_8_يمبورت_وردير_يمبورت_نوع_ابليكاتيون_باكاج": "flake8_import_order.ImportType.APPLICATION_PACKAGE",
    "فلاك_8_يمبورت_وردير_يمبورت_نوع_ابليكاتيون_ريلاتيف": "flake8_import_order.ImportType.APPLICATION_RELATIVE",
    "فلاك_8_يمبورت_وردير_يمبورت_نوع_ستدليب": "flake8_import_order.ImportType.STDLIB",
    "فلاك_8_يمبورت_وردير_يمبورت_نوع_فوتور": "flake8_import_order.ImportType.FUTURE",
}

IMPORT_MODULES = ['flake8_import_order', 'flake8_import_order.checker', 'flake8_import_order.flake8_linter', 'flake8_import_order.styles']
IMPORT_CHECK = r"(?<![\w.])(?:flake8_import_order)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FLAKE8_IMPORT_ORDER_HELP = [
    "# flake8_import_order - مكتبة flake8_import_order للغة APL",
]

_FLAKE8_IMPORT_ORDER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _flake8_import_order_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FLAKE8_IMPORT_ORDER_CONSTS:
        return FLAKE8_IMPORT_ORDER_CONSTS[word]
    if word in FLAKE8_IMPORT_ORDER_FUNCS:
        return FLAKE8_IMPORT_ORDER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FLAKE8_IMPORT_ORDER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FLAKE8_IMPORT_ORDER_TOKEN.sub(_flake8_import_order_replace, text)
