"""مولّد تلقائياً — مكتبة cwltest لـ APL.

مكتبة cwltest للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية cwltest، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CWLTEST_FUNCS = {
    "كولتيست_ارجبارسير_ارج_بارسير": "cwltest.argparser.arg_parser",
    "كولتيست_بلوجين_CWL_تيست_استثناء": "cwltest.plugin.CWLTestException",
    "كولتيست_بلوجين_CWL_عنصر": "cwltest.plugin.CWLItem",
    "كولتيست_بلوجين_CWL_عنصر_رونتيست": "cwltest.plugin.CWLItem.runtest",
    "كولتيست_بلوجين_CWL_عنصر_ريبر_فيلور": "cwltest.plugin.CWLItem.repr_failure",
    "كولتيست_بلوجين_CWL_عنصر_ريبورتينفو": "cwltest.plugin.CWLItem.reportinfo",
    "كولتيست_بلوجين_CWL_يامل_ملف": "cwltest.plugin.CWLYamlFile",
    "كولتيست_بلوجين_CWL_يامل_ملف_كوليكت": "cwltest.plugin.CWLYamlFile.collect",
    "كولتيست_بلوجين_بيتيست_ادهوكس": "cwltest.plugin.pytest_addhooks",
    "كولتيست_بلوجين_بيتيست_ادوبتيون": "cwltest.plugin.pytest_addoption",
    "كولتيست_بلوجين_بيتيست_سيسيونفينيش": "cwltest.plugin.pytest_sessionfinish",
    "كولتيست_بلوجين_بيتيست_كوليكت_ملف": "cwltest.plugin.pytest_collect_file",
    "كولتيست_بلوجين_بيتيست_كونفيجور": "cwltest.plugin.pytest_configure",
    "كولتيست_بلوجين_تيست_رونير": "cwltest.plugin.TestRunner",
    "كولتيست_ستدفساكسيس_ابسباث": "cwltest.stdfsaccess.abspath",
    "كولتيست_ستدفساكسيس_ستد_فس_اكسيس": "cwltest.stdfsaccess.StdFsAccess",
    "كولتيست_ستدفساكسيس_ستد_فس_اكسيس_افتح": "cwltest.stdfsaccess.StdFsAccess.open",
    "كولتيست_ستدفساكسيس_ستد_فس_اكسيس_حجم": "cwltest.stdfsaccess.StdFsAccess.size",
    "كولتيست_ستدفساكسيس_ستد_فس_اكسيس_يسدير": "cwltest.stdfsaccess.StdFsAccess.isdir",
    "كولتيست_ستدفساكسيس_ستد_فس_اكسيس_يسفيل": "cwltest.stdfsaccess.StdFsAccess.isfile",
    "كولتيست_كومبار_كومبار": "cwltest.compare.compare",
    "كولتيست_كومبار_كومبار_فيل": "cwltest.compare.CompareFail",
    "كولتيست_كومبار_كومبار_فيل_فورمات": "cwltest.compare.CompareFail.format",
    "كولتيست_مين_مين": "cwltest.main.main",
    "كولتيست_هوكس_بيتيست_كول_يكسيكوت_تيست": "cwltest.hooks.pytest_cwl_execute_test",
    "كولتيست_وتيلس_CWL_تيست_إعداد": "cwltest.utils.CWLTestConfig",
    "كولتيست_وتيلس_CWL_تيست_ريبورت": "cwltest.utils.CWLTestReport",
    "كولتيست_وتيلس_ابسوري": "cwltest.utils.absuri",
    "كولتيست_وتيلس_بارس_ريسولتس": "cwltest.utils.parse_results",
    "كولتيست_وتيلس_بريبار_تيست_باثس": "cwltest.utils.prepare_test_paths",
    "كولتيست_وتيلس_بريبار_تيست_كوماند": "cwltest.utils.prepare_test_command",
    "كولتيست_وتيلس_تيست_نتيجة": "cwltest.utils.TestResult",
    "كولتيست_وتيلس_تيست_نتيجة_إنشاء_تيست_كاس": "cwltest.utils.TestResult.create_test_case",
    "كولتيست_وتيلس_تيست_نتيجة_إنشاء_ريبورت_ينتري": "cwltest.utils.TestResult.create_report_entry",
    "كولتيست_وتيلس_جلب_تيست_رقم_حسب_مفتاح": "cwltest.utils.get_test_number_by_key",
    "كولتيست_وتيلس_جينيرات_بادجيس": "cwltest.utils.generate_badges",
    "كولتيست_وتيلس_حمّل_اند_فاليدات_تيستس": "cwltest.utils.load_and_validate_tests",
    "كولتيست_وتيلس_حمّل_وبتيونال_فساكسيس_بلوجين": "cwltest.utils.load_optional_fsaccess_plugin",
    "كولتيست_وتيلس_شغّل_تيست_بلين": "cwltest.utils.run_test_plain",
    "كولتيست_وتيلس_شورتنام": "cwltest.utils.shortname",
}

CWLTEST_CONSTS = {
    "كولتيست_ارجبارسير_افتراضي_مهلة": "cwltest.argparser.DEFAULT_TIMEOUT",
    "كولتيست_افتراضي_مهلة": "cwltest.DEFAULT_TIMEOUT",
    "كولتيست_بلوجين_TYPE_تشيكينج": "cwltest.plugin.TYPE_CHECKING",
    "كولتيست_بلوجين_ريكويريد": "cwltest.plugin.REQUIRED",
    "كولتيست_بلوجين_ونسوبورتيد_فيتور": "cwltest.plugin.UNSUPPORTED_FEATURE",
    "كولتيست_ريكويريد": "cwltest.REQUIRED",
    "كولتيست_مين_بريفيكس": "cwltest.main.PREFIX",
    "كولتيست_مين_سوفيكس": "cwltest.main.SUFFIX",
    "كولتيست_وتيلس_ريكويريد": "cwltest.utils.REQUIRED",
    "كولتيست_وتيلس_ونسوبورتيد_فيتور": "cwltest.utils.UNSUPPORTED_FEATURE",
    "كولتيست_ونسوبورتيد_فيتور": "cwltest.UNSUPPORTED_FEATURE",
}

IMPORT_MODULES = ['cwltest', 'cwltest.argparser', 'cwltest.compare', 'cwltest.hooks', 'cwltest.main', 'cwltest.plugin', 'cwltest.stdfsaccess', 'cwltest.utils']
IMPORT_CHECK = r"(?<![\w.])(?:cwltest)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CWLTEST_HELP = [
    "# cwltest - مكتبة cwltest للغة APL",
]

_CWLTEST_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _cwltest_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CWLTEST_CONSTS:
        return CWLTEST_CONSTS[word]
    if word in CWLTEST_FUNCS:
        return CWLTEST_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CWLTEST_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CWLTEST_TOKEN.sub(_cwltest_replace, text)
