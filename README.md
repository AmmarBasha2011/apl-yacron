Last updated: 2026-12-20

# مكتبة yacron للغة APL

مكتبة yacron للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `yacron`.

## التثبيت

```
عمار مكتبة تحميل yacron
```

أو من داخل مشروعك:

```apl
استورد yacron
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `yacron`، فلازم تكون متسطبة:

```
pip install yacron
```

## الكلمات اللي بتضيفها

**56 عنصراً عربياً** (الدوال: 54، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ياك_رون_إعداد_إعداد_خطأ` | `yacron.config.ConfigError` | دالة |
| `ياك_رون_إعداد_بارس_إعداد` | `yacron.config.parse_config` | دالة |
| `ياك_رون_إعداد_بارس_إعداد_ملف` | `yacron.config.parse_config_file` | دالة |
| `ياك_رون_إعداد_بارس_إعداد_نص` | `yacron.config.parse_config_string` | دالة |
| `ياك_رون_إعداد_بارس_ينفيرونمينت_ملف` | `yacron.config.parse_environment_file` | دالة |
| `ياك_رون_إعداد_جوب_إعداد` | `yacron.config.JobConfig` | دالة |
| `ياك_رون_إعداد_ميرجيديكتس` | `yacron.config.mergedicts` | دالة |
| `ياك_رون_إعداد_ياكرون_إعداد` | `yacron.config.YacronConfig` | دالة |
| `ياك_رون_جوب_تدفق_ريدير` | `yacron.job.StreamReader` | دالة |
| `ياك_رون_جوب_تدفق_ريدير_اربط` | `yacron.job.StreamReader.join` | دالة |
| `ياك_رون_جوب_جوب_إعادة_محاولة_حالة` | `yacron.job.JobRetryState` | دالة |
| `ياك_رون_جوب_جوب_إعادة_محاولة_حالة_التالي_تأخير` | `yacron.job.JobRetryState.next_delay` | دالة |
| `ياك_رون_جوب_رونينج_جوب` | `yacron.job.RunningJob` | دالة |
| `ياك_رون_جوب_رونينج_جوب_انتظار` | `yacron.job.RunningJob.wait` | دالة |
| `ياك_رون_جوب_رونينج_جوب_بدء` | `yacron.job.RunningJob.start` | دالة |
| `ياك_رون_جوب_رونينج_جوب_ريبورت_بيرمانينت_فيلور` | `yacron.job.RunningJob.report_permanent_failure` | دالة |
| `ياك_رون_جوب_رونينج_جوب_ريبورت_سوكسيس` | `yacron.job.RunningJob.report_success` | دالة |
| `ياك_رون_جوب_رونينج_جوب_ريبورت_فيلور` | `yacron.job.RunningJob.report_failure` | دالة |
| `ياك_رون_جوب_رونينج_جوب_كانسيل` | `yacron.job.RunningJob.cancel` | دالة |
| `ياك_رون_جوب_ريبورتير` | `yacron.job.Reporter` | دالة |
| `ياك_رون_جوب_ريبورتير_ريبورت` | `yacron.job.Reporter.report` | دالة |
| `ياك_رون_جوب_سينتري_ريبورتير` | `yacron.job.SentryReporter` | دالة |
| `ياك_رون_جوب_سينتري_ريبورتير_ريبورت` | `yacron.job.SentryReporter.report` | دالة |
| `ياك_رون_جوب_شيل_ريبورتير` | `yacron.job.ShellReporter` | دالة |
| `ياك_رون_جوب_شيل_ريبورتير_ريبورت` | `yacron.job.ShellReporter.report` | دالة |
| `ياك_رون_جوب_فيكسوب_بينستالير_ينف` | `yacron.job.fixup_pyinstaller_env` | دالة |
| `ياك_رون_جوب_ميل_ريبورتير` | `yacron.job.MailReporter` | دالة |
| `ياك_رون_جوب_ميل_ريبورتير_ريبورت` | `yacron.job.MailReporter.report` | دالة |
| `ياك_رون_ستاتسد_ستاتسد_جوب_متري_وريتير` | `yacron.statsd.StatsdJobMetricWriter` | دالة |
| `ياك_رون_ستاتسد_ستاتسد_جوب_متري_وريتير_جوب_ستارتيد` | `yacron.statsd.StatsdJobMetricWriter.job_started` | دالة |
| `ياك_رون_ستاتسد_ستاتسد_جوب_متري_وريتير_جوب_ستوبيد` | `yacron.statsd.StatsdJobMetricWriter.job_stopped` | دالة |
| `ياك_رون_ستاتسد_ستاتسد_كلينت_بروتوكول` | `yacron.statsd.StatsdClientProtocol` | دالة |
| `ياك_رون_ستاتسد_ستاتسد_كلينت_بروتوكول_خطأ_ريسيفيد` | `yacron.statsd.StatsdClientProtocol.error_received` | دالة |
| `ياك_رون_ستاتسد_ستاتسد_كلينت_بروتوكول_داتاجرام_ريسيفيد` | `yacron.statsd.StatsdClientProtocol.datagram_received` | دالة |
| `ياك_رون_ستاتسد_ستاتسد_كلينت_بروتوكول_كونيكتيون_لوست` | `yacron.statsd.StatsdClientProtocol.connection_lost` | دالة |
| `ياك_رون_ستاتسد_ستاتسد_كلينت_بروتوكول_كونيكتيون_ماد` | `yacron.statsd.StatsdClientProtocol.connection_made` | دالة |
| `ياك_رون_ستاتسد_سيند_إلى_ستاتسد` | `yacron.statsd.send_to_statsd` | دالة |
| `ياك_رون_كرون_التالي_نوم_ينتيرفال` | `yacron.cron.next_sleep_interval` | دالة |
| `ياك_رون_كرون_جلب_نو` | `yacron.cron.get_now` | دالة |
| `ياك_رون_كرون_كرون` | `yacron.cron.Cron` | دالة |
| `ياك_رون_كرون_كرون_بدء_إيقاف_ويب_اب` | `yacron.cron.Cron.start_stop_web_app` | دالة |
| `ياك_رون_كرون_كرون_جوب_شاولد_شغّل` | `yacron.cron.Cron.job_should_run` | دالة |
| `ياك_رون_كرون_كرون_حدّث_إعداد` | `yacron.cron.Cron.update_config` | دالة |
| `ياك_رون_كرون_كرون_سباون_جوبس` | `yacron.cron.Cron.spawn_jobs` | دالة |
| `ياك_رون_كرون_كرون_ستشيدول_إعادة_محاولة_جوب` | `yacron.cron.Cron.schedule_retry_job` | دالة |
| `ياك_رون_كرون_كرون_سيجنال_شوتدون` | `yacron.cron.Cron.signal_shutdown` | دالة |
| `ياك_رون_كرون_كرون_شغّل` | `yacron.cron.Cron.run` | دالة |
| `ياك_رون_كرون_كرون_كانسيل_جوب_ريتريس` | `yacron.cron.Cron.cancel_job_retries` | دالة |
| `ياك_رون_كرون_كرون_لاونتش_ستشيدوليد_جوب` | `yacron.cron.Cron.launch_scheduled_job` | دالة |
| `ياك_رون_كرون_كرون_ميب_لاونتش_جوب` | `yacron.cron.Cron.maybe_launch_job` | دالة |
| `ياك_رون_كرون_كرون_هاندل_جوب_سوكسيس` | `yacron.cron.Cron.handle_job_success` | دالة |
| `ياك_رون_كرون_كرون_هاندل_جوب_فيلور` | `yacron.cron.Cron.handle_job_failure` | دالة |
| `ياك_رون_كرون_وقت_طبيعي` | `yacron.cron.naturaltime` | دالة |
| `ياك_رون_كرون_ويب_سيت_فروم_ورل` | `yacron.cron.web_site_from_url` | دالة |
| `ياك_رون_إعداد_افتراضي_BODY_تيمبلات` | `yacron.config.DEFAULT_BODY_TEMPLATE` | ثابت |
| `ياك_رون_إعداد_افتراضي_سوبجيكت_تيمبلات` | `yacron.config.DEFAULT_SUBJECT_TEMPLATE` | ثابت |
