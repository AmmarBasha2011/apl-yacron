"""مولّد تلقائياً — مكتبة yacron لـ APL.

مكتبة yacron للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية yacron، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

YACRON_FUNCS = {
    "ياك_رون_إعداد_إعداد_خطأ": "yacron.config.ConfigError",
    "ياك_رون_إعداد_بارس_إعداد": "yacron.config.parse_config",
    "ياك_رون_إعداد_بارس_إعداد_ملف": "yacron.config.parse_config_file",
    "ياك_رون_إعداد_بارس_إعداد_نص": "yacron.config.parse_config_string",
    "ياك_رون_إعداد_بارس_ينفيرونمينت_ملف": "yacron.config.parse_environment_file",
    "ياك_رون_إعداد_جوب_إعداد": "yacron.config.JobConfig",
    "ياك_رون_إعداد_ميرجيديكتس": "yacron.config.mergedicts",
    "ياك_رون_إعداد_ياكرون_إعداد": "yacron.config.YacronConfig",
    "ياك_رون_جوب_تدفق_ريدير": "yacron.job.StreamReader",
    "ياك_رون_جوب_تدفق_ريدير_اربط": "yacron.job.StreamReader.join",
    "ياك_رون_جوب_جوب_إعادة_محاولة_حالة": "yacron.job.JobRetryState",
    "ياك_رون_جوب_جوب_إعادة_محاولة_حالة_التالي_تأخير": "yacron.job.JobRetryState.next_delay",
    "ياك_رون_جوب_رونينج_جوب": "yacron.job.RunningJob",
    "ياك_رون_جوب_رونينج_جوب_انتظار": "yacron.job.RunningJob.wait",
    "ياك_رون_جوب_رونينج_جوب_بدء": "yacron.job.RunningJob.start",
    "ياك_رون_جوب_رونينج_جوب_ريبورت_بيرمانينت_فيلور": "yacron.job.RunningJob.report_permanent_failure",
    "ياك_رون_جوب_رونينج_جوب_ريبورت_سوكسيس": "yacron.job.RunningJob.report_success",
    "ياك_رون_جوب_رونينج_جوب_ريبورت_فيلور": "yacron.job.RunningJob.report_failure",
    "ياك_رون_جوب_رونينج_جوب_كانسيل": "yacron.job.RunningJob.cancel",
    "ياك_رون_جوب_ريبورتير": "yacron.job.Reporter",
    "ياك_رون_جوب_ريبورتير_ريبورت": "yacron.job.Reporter.report",
    "ياك_رون_جوب_سينتري_ريبورتير": "yacron.job.SentryReporter",
    "ياك_رون_جوب_سينتري_ريبورتير_ريبورت": "yacron.job.SentryReporter.report",
    "ياك_رون_جوب_شيل_ريبورتير": "yacron.job.ShellReporter",
    "ياك_رون_جوب_شيل_ريبورتير_ريبورت": "yacron.job.ShellReporter.report",
    "ياك_رون_جوب_فيكسوب_بينستالير_ينف": "yacron.job.fixup_pyinstaller_env",
    "ياك_رون_جوب_ميل_ريبورتير": "yacron.job.MailReporter",
    "ياك_رون_جوب_ميل_ريبورتير_ريبورت": "yacron.job.MailReporter.report",
    "ياك_رون_ستاتسد_ستاتسد_جوب_متري_وريتير": "yacron.statsd.StatsdJobMetricWriter",
    "ياك_رون_ستاتسد_ستاتسد_جوب_متري_وريتير_جوب_ستارتيد": "yacron.statsd.StatsdJobMetricWriter.job_started",
    "ياك_رون_ستاتسد_ستاتسد_جوب_متري_وريتير_جوب_ستوبيد": "yacron.statsd.StatsdJobMetricWriter.job_stopped",
    "ياك_رون_ستاتسد_ستاتسد_كلينت_بروتوكول": "yacron.statsd.StatsdClientProtocol",
    "ياك_رون_ستاتسد_ستاتسد_كلينت_بروتوكول_خطأ_ريسيفيد": "yacron.statsd.StatsdClientProtocol.error_received",
    "ياك_رون_ستاتسد_ستاتسد_كلينت_بروتوكول_داتاجرام_ريسيفيد": "yacron.statsd.StatsdClientProtocol.datagram_received",
    "ياك_رون_ستاتسد_ستاتسد_كلينت_بروتوكول_كونيكتيون_لوست": "yacron.statsd.StatsdClientProtocol.connection_lost",
    "ياك_رون_ستاتسد_ستاتسد_كلينت_بروتوكول_كونيكتيون_ماد": "yacron.statsd.StatsdClientProtocol.connection_made",
    "ياك_رون_ستاتسد_سيند_إلى_ستاتسد": "yacron.statsd.send_to_statsd",
    "ياك_رون_كرون_التالي_نوم_ينتيرفال": "yacron.cron.next_sleep_interval",
    "ياك_رون_كرون_جلب_نو": "yacron.cron.get_now",
    "ياك_رون_كرون_كرون": "yacron.cron.Cron",
    "ياك_رون_كرون_كرون_بدء_إيقاف_ويب_اب": "yacron.cron.Cron.start_stop_web_app",
    "ياك_رون_كرون_كرون_جوب_شاولد_شغّل": "yacron.cron.Cron.job_should_run",
    "ياك_رون_كرون_كرون_حدّث_إعداد": "yacron.cron.Cron.update_config",
    "ياك_رون_كرون_كرون_سباون_جوبس": "yacron.cron.Cron.spawn_jobs",
    "ياك_رون_كرون_كرون_ستشيدول_إعادة_محاولة_جوب": "yacron.cron.Cron.schedule_retry_job",
    "ياك_رون_كرون_كرون_سيجنال_شوتدون": "yacron.cron.Cron.signal_shutdown",
    "ياك_رون_كرون_كرون_شغّل": "yacron.cron.Cron.run",
    "ياك_رون_كرون_كرون_كانسيل_جوب_ريتريس": "yacron.cron.Cron.cancel_job_retries",
    "ياك_رون_كرون_كرون_لاونتش_ستشيدوليد_جوب": "yacron.cron.Cron.launch_scheduled_job",
    "ياك_رون_كرون_كرون_ميب_لاونتش_جوب": "yacron.cron.Cron.maybe_launch_job",
    "ياك_رون_كرون_كرون_هاندل_جوب_سوكسيس": "yacron.cron.Cron.handle_job_success",
    "ياك_رون_كرون_كرون_هاندل_جوب_فيلور": "yacron.cron.Cron.handle_job_failure",
    "ياك_رون_كرون_وقت_طبيعي": "yacron.cron.naturaltime",
    "ياك_رون_كرون_ويب_سيت_فروم_ورل": "yacron.cron.web_site_from_url",
}

YACRON_CONSTS = {
    "ياك_رون_إعداد_افتراضي_BODY_تيمبلات": "yacron.config.DEFAULT_BODY_TEMPLATE",
    "ياك_رون_إعداد_افتراضي_سوبجيكت_تيمبلات": "yacron.config.DEFAULT_SUBJECT_TEMPLATE",
}

IMPORT_MODULES = ['yacron', 'yacron.config', 'yacron.cron', 'yacron.job', 'yacron.statsd']
IMPORT_CHECK = r"(?<![\w.])(?:yacron)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

YACRON_HELP = [
    "# yacron - مكتبة yacron للغة APL",
]

_YACRON_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _yacron_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in YACRON_CONSTS:
        return YACRON_CONSTS[word]
    if word in YACRON_FUNCS:
        return YACRON_FUNCS[word] + (open_paren or "")
    return match.group(0)


def YACRON_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _YACRON_TOKEN.sub(_yacron_replace, text)
