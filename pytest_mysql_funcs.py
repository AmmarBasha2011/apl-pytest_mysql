"""مولّد تلقائياً — مكتبة pytest_mysql لـ APL.

مكتبة pytest_mysql للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pytest_mysql، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTEST_MYSQL_FUNCS = {
    "مكتبة_إعداد_جلب_إعداد": "pytest_mysql.config.get_config",
    "مكتبة_إعداد_مي_SQL_إعداد": "pytest_mysql.config.MySQLConfig",
    "مكتبة_بلوجين_بيتيست_ادوبتيون": "pytest_mysql.plugin.pytest_addoption",
    "مكتبة_فاكتوريس_بروسيس_ميسقل_بروك": "pytest_mysql.factories.process.mysql_proc",
    "مكتبة_فاكتوريس_كلينت_ميسقل": "pytest_mysql.factories.client.mysql",
    "مكتبة_فاكتوريس_نوبروسيس_ميسقل_نوبروك": "pytest_mysql.factories.noprocess.mysql_noproc",
    "مكتبة_يكسيبتيونس_بيتيست_مي_SQL_استثناء": "pytest_mysql.exceptions.PytestMySQLException",
    "مكتبة_يكسيبتيونس_داتاباس_يكسيستس": "pytest_mysql.exceptions.DatabaseExists",
    "مكتبة_يكسيبتيونس_سوكيت_مسار_تو_لونج": "pytest_mysql.exceptions.SocketPathTooLong",
    "مكتبة_يكسيبتيونس_فيرسيون_نوت_ديتيكتيد": "pytest_mysql.exceptions.VersionNotDetected",
    "مكتبة_يكسيبتيونس_مي_SQL_ونسوبورتيد": "pytest_mysql.exceptions.MySQLUnsupported",
    "مكتبة_يكسيكوتور_مي_SQL_يكسيكوتور": "pytest_mysql.executor.MySQLExecutor",
    "مكتبة_يكسيكوتور_مي_SQL_يكسيكوتور_إيقاف": "pytest_mysql.executor.MySQLExecutor.stop",
    "مكتبة_يكسيكوتور_مي_SQL_يكسيكوتور_بدء": "pytest_mysql.executor.MySQLExecutor.start",
    "مكتبة_يكسيكوتور_مي_SQL_يكسيكوتور_بعد_بدء_تشيك": "pytest_mysql.executor.MySQLExecutor.after_start_check",
    "مكتبة_يكسيكوتور_مي_SQL_يكسيكوتور_شوتدون": "pytest_mysql.executor.MySQLExecutor.shutdown",
    "مكتبة_يكسيكوتور_مي_SQL_يكسيكوتور_فيرسيون": "pytest_mysql.executor.MySQLExecutor.version",
    "مكتبة_يكسيكوتور_مي_SQL_يكسيكوتور_يمبليمينتاتيون": "pytest_mysql.executor.MySQLExecutor.implementation",
    "مكتبة_يكسيكوتور_مي_SQL_يكسيكوتور_ينيتياليز_ميسقلد": "pytest_mysql.executor.MySQLExecutor.initialize_mysqld",
    "مكتبة_يكسيكوتور_مي_SQL_يكسيكوتور_ينيتياليس_ميسقل_دب_ينستال": "pytest_mysql.executor.MySQLExecutor.initialise_mysql_db_install",
    "مكتبة_يكسيكوتور_نوب_نوب_مي_SQL_يكسيكوتور": "pytest_mysql.executor_noop.NoopMySQLExecutor",
    "مكتبة_يكسيكوتور_نوب_نوب_مي_SQL_يكسيكوتور_بدء": "pytest_mysql.executor_noop.NoopMySQLExecutor.start",
    "مكتبة_يكسيكوتور_نوب_نوب_مي_SQL_يكسيكوتور_رونينج": "pytest_mysql.executor_noop.NoopMySQLExecutor.running",
}

PYTEST_MYSQL_CONSTS = {
}

IMPORT_MODULES = ['pytest_mysql', 'pytest_mysql.config', 'pytest_mysql.exceptions', 'pytest_mysql.executor', 'pytest_mysql.executor_noop', 'pytest_mysql.factories.client', 'pytest_mysql.factories.noprocess', 'pytest_mysql.factories.process', 'pytest_mysql.plugin']
IMPORT_CHECK = r"(?<![\w.])(?:pytest_mysql)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTEST_MYSQL_HELP = [
    "# pytest_mysql - مكتبة pytest_mysql للغة APL",
]

_PYTEST_MYSQL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pytest_mysql_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTEST_MYSQL_CONSTS:
        return PYTEST_MYSQL_CONSTS[word]
    if word in PYTEST_MYSQL_FUNCS:
        return PYTEST_MYSQL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTEST_MYSQL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTEST_MYSQL_TOKEN.sub(_pytest_mysql_replace, text)
