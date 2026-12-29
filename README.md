Last updated: 2026-12-06

# مكتبة cwltest للغة APL

مكتبة cwltest للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `cwltest`.

## التثبيت

```
عمار مكتبة تحميل cwltest
```

أو من داخل مشروعك:

```apl
استورد cwltest
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `cwltest`، فلازم تكون متسطبة:

```
pip install cwltest
```

## الكلمات اللي بتضيفها

**51 عنصراً عربياً** (الدوال: 40، الثوابت: 11).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كولتيست_ارجبارسير_ارج_بارسير` | `cwltest.argparser.arg_parser` | دالة |
| `كولتيست_بلوجين_CWL_تيست_استثناء` | `cwltest.plugin.CWLTestException` | دالة |
| `كولتيست_بلوجين_CWL_عنصر` | `cwltest.plugin.CWLItem` | دالة |
| `كولتيست_بلوجين_CWL_عنصر_رونتيست` | `cwltest.plugin.CWLItem.runtest` | دالة |
| `كولتيست_بلوجين_CWL_عنصر_ريبر_فيلور` | `cwltest.plugin.CWLItem.repr_failure` | دالة |
| `كولتيست_بلوجين_CWL_عنصر_ريبورتينفو` | `cwltest.plugin.CWLItem.reportinfo` | دالة |
| `كولتيست_بلوجين_CWL_يامل_ملف` | `cwltest.plugin.CWLYamlFile` | دالة |
| `كولتيست_بلوجين_CWL_يامل_ملف_كوليكت` | `cwltest.plugin.CWLYamlFile.collect` | دالة |
| `كولتيست_بلوجين_بيتيست_ادهوكس` | `cwltest.plugin.pytest_addhooks` | دالة |
| `كولتيست_بلوجين_بيتيست_ادوبتيون` | `cwltest.plugin.pytest_addoption` | دالة |
| `كولتيست_بلوجين_بيتيست_سيسيونفينيش` | `cwltest.plugin.pytest_sessionfinish` | دالة |
| `كولتيست_بلوجين_بيتيست_كوليكت_ملف` | `cwltest.plugin.pytest_collect_file` | دالة |
| `كولتيست_بلوجين_بيتيست_كونفيجور` | `cwltest.plugin.pytest_configure` | دالة |
| `كولتيست_بلوجين_تيست_رونير` | `cwltest.plugin.TestRunner` | دالة |
| `كولتيست_ستدفساكسيس_ابسباث` | `cwltest.stdfsaccess.abspath` | دالة |
| `كولتيست_ستدفساكسيس_ستد_فس_اكسيس` | `cwltest.stdfsaccess.StdFsAccess` | دالة |
| `كولتيست_ستدفساكسيس_ستد_فس_اكسيس_افتح` | `cwltest.stdfsaccess.StdFsAccess.open` | دالة |
| `كولتيست_ستدفساكسيس_ستد_فس_اكسيس_حجم` | `cwltest.stdfsaccess.StdFsAccess.size` | دالة |
| `كولتيست_ستدفساكسيس_ستد_فس_اكسيس_يسدير` | `cwltest.stdfsaccess.StdFsAccess.isdir` | دالة |
| `كولتيست_ستدفساكسيس_ستد_فس_اكسيس_يسفيل` | `cwltest.stdfsaccess.StdFsAccess.isfile` | دالة |
| `كولتيست_كومبار_كومبار` | `cwltest.compare.compare` | دالة |
| `كولتيست_كومبار_كومبار_فيل` | `cwltest.compare.CompareFail` | دالة |
| `كولتيست_كومبار_كومبار_فيل_فورمات` | `cwltest.compare.CompareFail.format` | دالة |
| `كولتيست_مين_مين` | `cwltest.main.main` | دالة |
| `كولتيست_هوكس_بيتيست_كول_يكسيكوت_تيست` | `cwltest.hooks.pytest_cwl_execute_test` | دالة |
| `كولتيست_وتيلس_CWL_تيست_إعداد` | `cwltest.utils.CWLTestConfig` | دالة |
| `كولتيست_وتيلس_CWL_تيست_ريبورت` | `cwltest.utils.CWLTestReport` | دالة |
| `كولتيست_وتيلس_ابسوري` | `cwltest.utils.absuri` | دالة |
| `كولتيست_وتيلس_بارس_ريسولتس` | `cwltest.utils.parse_results` | دالة |
| `كولتيست_وتيلس_بريبار_تيست_باثس` | `cwltest.utils.prepare_test_paths` | دالة |
| `كولتيست_وتيلس_بريبار_تيست_كوماند` | `cwltest.utils.prepare_test_command` | دالة |
| `كولتيست_وتيلس_تيست_نتيجة` | `cwltest.utils.TestResult` | دالة |
| `كولتيست_وتيلس_تيست_نتيجة_إنشاء_تيست_كاس` | `cwltest.utils.TestResult.create_test_case` | دالة |
| `كولتيست_وتيلس_تيست_نتيجة_إنشاء_ريبورت_ينتري` | `cwltest.utils.TestResult.create_report_entry` | دالة |
| `كولتيست_وتيلس_جلب_تيست_رقم_حسب_مفتاح` | `cwltest.utils.get_test_number_by_key` | دالة |
| `كولتيست_وتيلس_جينيرات_بادجيس` | `cwltest.utils.generate_badges` | دالة |
| `كولتيست_وتيلس_حمّل_اند_فاليدات_تيستس` | `cwltest.utils.load_and_validate_tests` | دالة |
| `كولتيست_وتيلس_حمّل_وبتيونال_فساكسيس_بلوجين` | `cwltest.utils.load_optional_fsaccess_plugin` | دالة |
| `كولتيست_وتيلس_شغّل_تيست_بلين` | `cwltest.utils.run_test_plain` | دالة |
| `كولتيست_وتيلس_شورتنام` | `cwltest.utils.shortname` | دالة |
| `كولتيست_ارجبارسير_افتراضي_مهلة` | `cwltest.argparser.DEFAULT_TIMEOUT` | ثابت |
| `كولتيست_افتراضي_مهلة` | `cwltest.DEFAULT_TIMEOUT` | ثابت |
| `كولتيست_بلوجين_TYPE_تشيكينج` | `cwltest.plugin.TYPE_CHECKING` | ثابت |
| `كولتيست_بلوجين_ريكويريد` | `cwltest.plugin.REQUIRED` | ثابت |
| `كولتيست_بلوجين_ونسوبورتيد_فيتور` | `cwltest.plugin.UNSUPPORTED_FEATURE` | ثابت |
| `كولتيست_ريكويريد` | `cwltest.REQUIRED` | ثابت |
| `كولتيست_مين_بريفيكس` | `cwltest.main.PREFIX` | ثابت |
| `كولتيست_مين_سوفيكس` | `cwltest.main.SUFFIX` | ثابت |
| `كولتيست_وتيلس_ريكويريد` | `cwltest.utils.REQUIRED` | ثابت |
| `كولتيست_وتيلس_ونسوبورتيد_فيتور` | `cwltest.utils.UNSUPPORTED_FEATURE` | ثابت |
| `كولتيست_ونسوبورتيد_فيتور` | `cwltest.UNSUPPORTED_FEATURE` | ثابت |
