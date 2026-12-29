Last updated: 2026-12-05

# مكتبة rospkg للغة APL

مكتبة rospkg للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `rospkg`.

## التثبيت

```
عمار مكتبة تحميل rospkg
```

أو من داخل مشروعك:

```apl
استورد rospkg
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `rospkg`، فلازم تكون متسطبة:

```
pip install rospkg
```

## الكلمات اللي بتضيفها

**209 عنصراً عربياً** (الدوال: 146، الثوابت: 63).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `روسبكج_ديسترو_بزر_إعداد` | `rospkg.distro.BzrConfig` | دالة |
| `روسبكج_ديسترو_جلب_فكس_كونفيجس` | `rospkg.distro.get_vcs_configs` | دالة |
| `روسبكج_ديسترو_جيت_إعداد` | `rospkg.distro.GitConfig` | دالة |
| `روسبكج_ديسترو_حمّل_ديسترو` | `rospkg.distro.load_distro` | دالة |
| `روسبكج_ديسترو_حمّل_فكس_إعداد` | `rospkg.distro.load_vcs_config` | دالة |
| `روسبكج_ديسترو_دفكس_إعداد` | `rospkg.distro.DvcsConfig` | دالة |
| `روسبكج_ديسترو_دفكس_إعداد_جلب_برانتش` | `rospkg.distro.DvcsConfig.get_branch` | دالة |
| `روسبكج_ديسترو_دفكس_إعداد_حمّل` | `rospkg.distro.DvcsConfig.load` | دالة |
| `روسبكج_ديسترو_ديسترو` | `rospkg.distro.Distro` | دالة |
| `روسبكج_ديسترو_ديسترو_إلى_روسينستال` | `rospkg.distro.distro_to_rosinstall` | دالة |
| `روسبكج_ديسترو_ديسترو_جلب_ستاكس` | `rospkg.distro.Distro.get_stacks` | دالة |
| `روسبكج_ديسترو_ديسترو_ستاك` | `rospkg.distro.DistroStack` | دالة |
| `روسبكج_ديسترو_ديسترو_وري` | `rospkg.distro.distro_uri` | دالة |
| `روسبكج_ديسترو_سفن_إعداد` | `rospkg.distro.SvnConfig` | دالة |
| `روسبكج_ديسترو_سفن_إعداد_جلب_برانتش` | `rospkg.distro.SvnConfig.get_branch` | دالة |
| `روسبكج_ديسترو_سفن_إعداد_حمّل` | `rospkg.distro.SvnConfig.load` | دالة |
| `روسبكج_ديسترو_فاريانت` | `rospkg.distro.Variant` | دالة |
| `روسبكج_ديسترو_فاريانت_جلب_ستاك_ناميس` | `rospkg.distro.Variant.get_stack_names` | دالة |
| `روسبكج_ديسترو_فكس_إعداد` | `rospkg.distro.VcsConfig` | دالة |
| `روسبكج_ديسترو_فكس_إعداد_إلى_روسينستال` | `rospkg.distro.VcsConfig.to_rosinstall` | دالة |
| `روسبكج_ديسترو_فكس_إعداد_جلب_برانتش` | `rospkg.distro.VcsConfig.get_branch` | دالة |
| `روسبكج_ديسترو_فكس_إعداد_حمّل` | `rospkg.distro.VcsConfig.load` | دالة |
| `روسبكج_ديسترو_كورينت_ديسترو_كودينام` | `rospkg.distro.current_distro_codename` | دالة |
| `روسبكج_ديسترو_هج_إعداد` | `rospkg.distro.HgConfig` | دالة |
| `روسبكج_ديسترو_يكسباند_رول` | `rospkg.distro.expand_rule` | دالة |
| `روسبكج_ديسترو_ينفاليد_ديسترو` | `rospkg.distro.InvalidDistro` | دالة |
| `روسبكج_روسباك_جلب_باكاج_اسم` | `rospkg.rospack.get_package_name` | دالة |
| `روسبكج_روسباك_جلب_ستاك_فيرسيون_حسب_دير` | `rospkg.rospack.get_stack_version_by_dir` | دالة |
| `روسبكج_روسباك_روس_باك` | `rospkg.rospack.RosPack` | دالة |
| `روسبكج_روسباك_روس_باك_جلب_روسديبس` | `rospkg.rospack.RosPack.get_rosdeps` | دالة |
| `روسبكج_روسباك_روس_باك_ستاك_من` | `rospkg.rospack.RosPack.stack_of` | دالة |
| `روسبكج_روسباك_روس_ستاك` | `rospkg.rospack.RosStack` | دالة |
| `روسبكج_روسباك_روس_ستاك_باكاجيس_من` | `rospkg.rospack.RosStack.packages_of` | دالة |
| `روسبكج_روسباك_روس_ستاك_جلب_ستاك_فيرسيون` | `rospkg.rospack.RosStack.get_stack_version` | دالة |
| `روسبكج_روسباك_قائمة_حسب_مسار` | `rospkg.rospack.list_by_path` | دالة |
| `روسبكج_روسباك_مانيفيست_ماناجير` | `rospkg.rospack.ManifestManager` | دالة |
| `روسبكج_روسباك_مانيفيست_ماناجير_جلب_ديبيندس` | `rospkg.rospack.ManifestManager.get_depends` | دالة |
| `روسبكج_روسباك_مانيفيست_ماناجير_جلب_ديبيندس_عند` | `rospkg.rospack.ManifestManager.get_depends_on` | دالة |
| `روسبكج_روسباك_مانيفيست_ماناجير_جلب_روس_باثس` | `rospkg.rospack.ManifestManager.get_ros_paths` | دالة |
| `روسبكج_روسباك_مانيفيست_ماناجير_جلب_كوستوم_ذاكرة_مؤقتة` | `rospkg.rospack.ManifestManager.get_custom_cache` | دالة |
| `روسبكج_روسباك_مانيفيست_ماناجير_جلب_مانيفيست` | `rospkg.rospack.ManifestManager.get_manifest` | دالة |
| `روسبكج_روسباك_مانيفيست_ماناجير_جلب_مسار` | `rospkg.rospack.ManifestManager.get_path` | دالة |
| `روسبكج_روسباك_مانيفيست_ماناجير_جلب_ينستانك` | `rospkg.rospack.ManifestManager.get_instance` | دالة |
| `روسبكج_روسباك_مانيفيست_ماناجير_ضبط_كوستوم_ذاكرة_مؤقتة` | `rospkg.rospack.ManifestManager.set_custom_cache` | دالة |
| `روسبكج_روسباك_مانيفيست_ماناجير_قائمة` | `rospkg.rospack.ManifestManager.list` | دالة |
| `روسبكج_روسباك_يكسباند_إلى_باكاجيس` | `rospkg.rospack.expand_to_packages` | دالة |
| `روسبكج_روسفيرسيون_برينت_ويثاوت_نيولين` | `rospkg.rosversion.print_without_newline` | دالة |
| `روسبكج_روسفيرسيون_جلب_ديسترو_اسم_فروم_روسكور` | `rospkg.rosversion.get_distro_name_from_roscore` | دالة |
| `روسبكج_روسفيرسيون_جلب_فيرسيون_فروم_باكاج_اسم` | `rospkg.rosversion.get_version_from_package_name` | دالة |
| `روسبكج_روسفيرسيون_مين` | `rospkg.rosversion.main` | دالة |
| `روسبكج_ستاك_بارس_ستاك` | `rospkg.stack.parse_stack` | دالة |
| `روسبكج_ستاك_بارس_ستاك_ملف` | `rospkg.stack.parse_stack_file` | دالة |
| `روسبكج_ستاك_ستاك` | `rospkg.stack.Stack` | دالة |
| `روسبكج_ستاك_ينفاليد_ستاك` | `rospkg.stack.InvalidStack` | دالة |
| `روسبكج_كومون_ريساورك_نوت_فاوند` | `rospkg.common.ResourceNotFound` | دالة |
| `روسبكج_مانيفيست_بارس_مانيفيست` | `rospkg.manifest.parse_manifest` | دالة |
| `روسبكج_مانيفيست_بارس_مانيفيست_ملف` | `rospkg.manifest.parse_manifest_file` | دالة |
| `روسبكج_مانيفيست_بلاتفورم` | `rospkg.manifest.Platform` | دالة |
| `روسبكج_مانيفيست_ديبيند` | `rospkg.manifest.Depend` | دالة |
| `روسبكج_مانيفيست_روس_ديب` | `rospkg.manifest.RosDep` | دالة |
| `روسبكج_مانيفيست_مانيفيست` | `rospkg.manifest.Manifest` | دالة |
| `روسبكج_مانيفيست_مانيفيست_جلب_يكسبورت` | `rospkg.manifest.Manifest.get_export` | دالة |
| `روسبكج_مانيفيست_يكسبورت` | `rospkg.manifest.Export` | دالة |
| `روسبكج_مانيفيست_يكسبورت_جلب` | `rospkg.manifest.Export.get` | دالة |
| `روسبكج_مانيفيست_ينفاليد_مانيفيست` | `rospkg.manifest.InvalidManifest` | دالة |
| `روسبكج_وس_ديتيكت_OSX` | `rospkg.os_detect.OSX` | دالة |
| `روسبكج_وس_ديتيكت_OSX_جلب_فيرسيون` | `rospkg.os_detect.OSX.get_version` | دالة |
| `روسبكج_وس_ديتيكت_OSX_جلب_كودينام` | `rospkg.os_detect.OSX.get_codename` | دالة |
| `روسبكج_وس_ديتيكت_OSX_هل_وس` | `rospkg.os_detect.OSX.is_os` | دالة |
| `روسبكج_وس_ديتيكت_QNX` | `rospkg.os_detect.QNX` | دالة |
| `روسبكج_وس_ديتيكت_QNX_جلب_فيرسيون` | `rospkg.os_detect.QNX.get_version` | دالة |
| `روسبكج_وس_ديتيكت_QNX_جلب_كودينام` | `rospkg.os_detect.QNX.get_codename` | دالة |
| `روسبكج_وس_ديتيكت_QNX_هل_وس` | `rospkg.os_detect.QNX.is_os` | دالة |
| `روسبكج_وس_ديتيكت_ارتش` | `rospkg.os_detect.Arch` | دالة |
| `روسبكج_وس_ديتيكت_ارتش_جلب_فيرسيون` | `rospkg.os_detect.Arch.get_version` | دالة |
| `روسبكج_وس_ديتيكت_ارتش_جلب_كودينام` | `rospkg.os_detect.Arch.get_codename` | دالة |
| `روسبكج_وس_ديتيكت_ارتش_هل_وس` | `rospkg.os_detect.Arch.is_os` | دالة |
| `روسبكج_وس_ديتيكت_افتح_سوس` | `rospkg.os_detect.OpenSuse` | دالة |
| `روسبكج_وس_ديتيكت_افتح_سوس_جلب_فيرسيون` | `rospkg.os_detect.OpenSuse.get_version` | دالة |
| `روسبكج_وس_ديتيكت_افتح_سوس_جلب_كودينام` | `rospkg.os_detect.OpenSuse.get_codename` | دالة |
| `روسبكج_وس_ديتيكت_افتح_سوس_هل_وس` | `rospkg.os_detect.OpenSuse.is_os` | دالة |
| `روسبكج_وس_ديتيكت_افتح_يمبيديد` | `rospkg.os_detect.OpenEmbedded` | دالة |
| `روسبكج_وس_ديتيكت_افتح_يمبيديد_جلب_فيرسيون` | `rospkg.os_detect.OpenEmbedded.get_version` | دالة |
| `روسبكج_وس_ديتيكت_افتح_يمبيديد_جلب_كودينام` | `rospkg.os_detect.OpenEmbedded.get_codename` | دالة |
| `روسبكج_وس_ديتيكت_افتح_يمبيديد_هل_وس` | `rospkg.os_detect.OpenEmbedded.is_os` | دالة |
| `روسبكج_وس_ديتيكت_اقرأ_وس_ريليس` | `rospkg.os_detect.read_os_release` | دالة |
| `روسبكج_وس_ديتيكت_اقرأ_يسوي` | `rospkg.os_detect.read_issue` | دالة |
| `روسبكج_وس_ديتيكت_جينتو` | `rospkg.os_detect.Gentoo` | دالة |
| `روسبكج_وس_ديتيكت_جينتو_جلب_فيرسيون` | `rospkg.os_detect.Gentoo.get_version` | دالة |
| `روسبكج_وس_ديتيكت_جينتو_جلب_كودينام` | `rospkg.os_detect.Gentoo.get_codename` | دالة |
| `روسبكج_وس_ديتيكت_جينتو_هل_وس` | `rospkg.os_detect.Gentoo.is_os` | دالة |
| `روسبكج_وس_ديتيكت_ديبيان` | `rospkg.os_detect.Debian` | دالة |
| `روسبكج_وس_ديتيكت_ديبيان_جلب_كودينام` | `rospkg.os_detect.Debian.get_codename` | دالة |
| `روسبكج_وس_ديتيكت_سلاكوار` | `rospkg.os_detect.Slackware` | دالة |
| `روسبكج_وس_ديتيكت_سلاكوار_جلب_فيرسيون` | `rospkg.os_detect.Slackware.get_version` | دالة |
| `روسبكج_وس_ديتيكت_سلاكوار_جلب_كودينام` | `rospkg.os_detect.Slackware.get_codename` | دالة |
| `روسبكج_وس_ديتيكت_سلاكوار_هل_وس` | `rospkg.os_detect.Slackware.is_os` | دالة |
| `روسبكج_وس_ديتيكت_سيجوين` | `rospkg.os_detect.Cygwin` | دالة |
| `روسبكج_وس_ديتيكت_سيجوين_جلب_فيرسيون` | `rospkg.os_detect.Cygwin.get_version` | دالة |
| `روسبكج_وس_ديتيكت_سيجوين_جلب_كودينام` | `rospkg.os_detect.Cygwin.get_codename` | دالة |
| `روسبكج_وس_ديتيكت_سيجوين_هل_وس` | `rospkg.os_detect.Cygwin.is_os` | دالة |
| `روسبكج_وس_ديتيكت_فدو_ديتيكت` | `rospkg.os_detect.FdoDetect` | دالة |
| `روسبكج_وس_ديتيكت_فدو_ديتيكت_جلب_فيرسيون` | `rospkg.os_detect.FdoDetect.get_version` | دالة |
| `روسبكج_وس_ديتيكت_فدو_ديتيكت_جلب_كودينام` | `rospkg.os_detect.FdoDetect.get_codename` | دالة |
| `روسبكج_وس_ديتيكت_فدو_ديتيكت_هل_وس` | `rospkg.os_detect.FdoDetect.is_os` | دالة |
| `روسبكج_وس_ديتيكت_فري_BSD` | `rospkg.os_detect.FreeBSD` | دالة |
| `روسبكج_وس_ديتيكت_فري_BSD_جلب_فيرسيون` | `rospkg.os_detect.FreeBSD.get_version` | دالة |
| `روسبكج_وس_ديتيكت_فري_BSD_جلب_كودينام` | `rospkg.os_detect.FreeBSD.get_codename` | دالة |
| `روسبكج_وس_ديتيكت_فري_BSD_هل_وس` | `rospkg.os_detect.FreeBSD.is_os` | دالة |
| `روسبكج_وس_ديتيكت_فونتو` | `rospkg.os_detect.Funtoo` | دالة |
| `روسبكج_وس_ديتيكت_فونتو_هل_وس` | `rospkg.os_detect.Funtoo.is_os` | دالة |
| `روسبكج_وس_ديتيكت_كوندا` | `rospkg.os_detect.Conda` | دالة |
| `روسبكج_وس_ديتيكت_كوندا_جلب_فيرسيون` | `rospkg.os_detect.Conda.get_version` | دالة |
| `روسبكج_وس_ديتيكت_كوندا_جلب_كودينام` | `rospkg.os_detect.Conda.get_codename` | دالة |
| `روسبكج_وس_ديتيكت_كوندا_هل_وس` | `rospkg.os_detect.Conda.is_os` | دالة |
| `روسبكج_وس_ديتيكت_لسب_ديتيكت` | `rospkg.os_detect.LsbDetect` | دالة |
| `روسبكج_وس_ديتيكت_لسب_ديتيكت_جلب_فيرسيون` | `rospkg.os_detect.LsbDetect.get_version` | دالة |
| `روسبكج_وس_ديتيكت_لسب_ديتيكت_جلب_كودينام` | `rospkg.os_detect.LsbDetect.get_codename` | دالة |
| `روسبكج_وس_ديتيكت_لسب_ديتيكت_هل_وس` | `rospkg.os_detect.LsbDetect.is_os` | دالة |
| `روسبكج_وس_ديتيكت_مانجارو` | `rospkg.os_detect.Manjaro` | دالة |
| `روسبكج_وس_ديتيكت_نوافذ` | `rospkg.os_detect.Windows` | دالة |
| `روسبكج_وس_ديتيكت_نوافذ_جلب_فيرسيون` | `rospkg.os_detect.Windows.get_version` | دالة |
| `روسبكج_وس_ديتيكت_نوافذ_جلب_كودينام` | `rospkg.os_detect.Windows.get_codename` | دالة |
| `روسبكج_وس_ديتيكت_نوافذ_هل_وس` | `rospkg.os_detect.Windows.is_os` | دالة |
| `روسبكج_وس_ديتيكت_وس_ديتيكت` | `rospkg.os_detect.OsDetect` | دالة |
| `روسبكج_وس_ديتيكت_وس_ديتيكت_أضف_ديتيكتور` | `rospkg.os_detect.OsDetect.add_detector` | دالة |
| `روسبكج_وس_ديتيكت_وس_ديتيكت_جلب_اسم` | `rospkg.os_detect.OsDetect.get_name` | دالة |
| `روسبكج_وس_ديتيكت_وس_ديتيكت_جلب_ديتيكتور` | `rospkg.os_detect.OsDetect.get_detector` | دالة |
| `روسبكج_وس_ديتيكت_وس_ديتيكت_جلب_فيرسيون` | `rospkg.os_detect.OsDetect.get_version` | دالة |
| `روسبكج_وس_ديتيكت_وس_ديتيكت_جلب_كودينام` | `rospkg.os_detect.OsDetect.get_codename` | دالة |
| `روسبكج_وس_ديتيكت_وس_ديتيكت_ديتيكت_وس` | `rospkg.os_detect.OsDetect.detect_os` | دالة |
| `روسبكج_وس_ديتيكت_وس_ديتيكت_ريجيستير_افتراضي` | `rospkg.os_detect.OsDetect.register_default` | دالة |
| `روسبكج_وس_ديتيكت_وس_ديتيكتور` | `rospkg.os_detect.OsDetector` | دالة |
| `روسبكج_وس_ديتيكت_وس_ديتيكتور_جلب_فيرسيون` | `rospkg.os_detect.OsDetector.get_version` | دالة |
| `روسبكج_وس_ديتيكت_وس_ديتيكتور_جلب_كودينام` | `rospkg.os_detect.OsDetector.get_codename` | دالة |
| `روسبكج_وس_ديتيكت_وس_ديتيكتور_هل_وس` | `rospkg.os_detect.OsDetector.is_os` | دالة |
| `روسبكج_وس_ديتيكت_وس_نوت_ديتيكتيد` | `rospkg.os_detect.OsNotDetected` | دالة |
| `روسبكج_وس_ديتيكت_ونام_جلب_ماتشين` | `rospkg.os_detect.uname_get_machine` | دالة |
| `روسبكج_ينفيرونمينت_جلب_تيست_ريسولتس_دير` | `rospkg.environment.get_test_results_dir` | دالة |
| `روسبكج_ينفيرونمينت_جلب_روس_باثس` | `rospkg.environment.get_ros_paths` | دالة |
| `روسبكج_ينفيرونمينت_جلب_روس_باكاج_مسار` | `rospkg.environment.get_ros_package_path` | دالة |
| `روسبكج_ينفيرونمينت_جلب_روس_روت` | `rospkg.environment.get_ros_root` | دالة |
| `روسبكج_ينفيرونمينت_جلب_روس_هوم` | `rospkg.environment.get_ros_home` | دالة |
| `روسبكج_ينفيرونمينت_جلب_سجل_دير` | `rospkg.environment.get_log_dir` | دالة |
| `روسبكج_ينفيرونمينت_جلب_يتك_روس_دير` | `rospkg.environment.get_etc_ros_dir` | دالة |
| `روسبكج_ينفيرونمينت_عند_روس_مسار` | `rospkg.environment.on_ros_path` | دالة |
| `روسبكج_STACK_FILE` | `rospkg.STACK_FILE` | ثابت |
| `روسبكج_ديسترو_تاربال_URI_EVAL` | `rospkg.distro.TARBALL_URI_EVAL` | ثابت |
| `روسبكج_ديسترو_تاربال_فيرسيون_EVAL` | `rospkg.distro.TARBALL_VERSION_EVAL` | ثابت |
| `روسبكج_روسباك_STACK_FILE` | `rospkg.rospack.STACK_FILE` | ثابت |
| `روسبكج_روسباك_باكاج_FILE` | `rospkg.rospack.PACKAGE_FILE` | ثابت |
| `روسبكج_روسباك_مانيفيست_FILE` | `rospkg.rospack.MANIFEST_FILE` | ثابت |
| `روسبكج_روسفيرسيون_باكاج_FILE` | `rospkg.rosversion.PACKAGE_FILE` | ثابت |
| `روسبكج_كومون_ROS_STACK` | `rospkg.common.ROS_STACK` | ثابت |
| `روسبكج_كومون_STACK_FILE` | `rospkg.common.STACK_FILE` | ثابت |
| `روسبكج_كومون_باكاج_FILE` | `rospkg.common.PACKAGE_FILE` | ثابت |
| `روسبكج_كومون_مانيفيست_FILE` | `rospkg.common.MANIFEST_FILE` | ثابت |
| `روسبكج_مانيفيست_FILE` | `rospkg.MANIFEST_FILE` | ثابت |
| `روسبكج_مانيفيست_STACK_FILE` | `rospkg.manifest.STACK_FILE` | ثابت |
| `روسبكج_مانيفيست_باكاج_FILE` | `rospkg.manifest.PACKAGE_FILE` | ثابت |
| `روسبكج_مانيفيست_مانيفيست_FILE` | `rospkg.manifest.MANIFEST_FILE` | ثابت |
| `روسبكج_وس_ديتيكت_OS_ARCH` | `rospkg.os_detect.OS_ARCH` | ثابت |
| `روسبكج_وس_ديتيكت_OS_CONDA` | `rospkg.os_detect.OS_CONDA` | ثابت |
| `روسبكج_وس_ديتيكت_OS_MINT` | `rospkg.os_detect.OS_MINT` | ثابت |
| `روسبكج_وس_ديتيكت_OS_MX` | `rospkg.os_detect.OS_MX` | ثابت |
| `روسبكج_وس_ديتيكت_OS_NEON` | `rospkg.os_detect.OS_NEON` | ثابت |
| `روسبكج_وس_ديتيكت_OS_NIXOS` | `rospkg.os_detect.OS_NIXOS` | ثابت |
| `روسبكج_وس_ديتيكت_OS_OSX` | `rospkg.os_detect.OS_OSX` | ثابت |
| `روسبكج_وس_ديتيكت_OS_POP` | `rospkg.os_detect.OS_POP` | ثابت |
| `روسبكج_وس_ديتيكت_OS_QNX` | `rospkg.os_detect.OS_QNX` | ثابت |
| `روسبكج_وس_ديتيكت_OS_RHEL` | `rospkg.os_detect.OS_RHEL` | ثابت |
| `روسبكج_وس_ديتيكت_OS_ROCKY` | `rospkg.os_detect.OS_ROCKY` | ثابت |
| `روسبكج_وس_ديتيكت_OS_SLES` | `rospkg.os_detect.OS_SLES` | ثابت |
| `روسبكج_وس_ديتيكت_OS_TIZEN` | `rospkg.os_detect.OS_TIZEN` | ثابت |
| `روسبكج_وس_ديتيكت_OS_ZORIN` | `rospkg.os_detect.OS_ZORIN` | ثابت |
| `روسبكج_وس_ديتيكت_OS_البين` | `rospkg.os_detect.OS_ALPINE` | ثابت |
| `روسبكج_وس_ديتيكت_OS_المالينوكس` | `rospkg.os_detect.OS_ALMALINUX` | ثابت |
| `روسبكج_وس_ديتيكت_OS_امازون` | `rospkg.os_detect.OS_AMAZON` | ثابت |
| `روسبكج_وس_ديتيكت_OS_بويلدروت` | `rospkg.os_detect.OS_BUILDROOT` | ثابت |
| `روسبكج_وس_ديتيكت_OS_جينتو` | `rospkg.os_detect.OS_GENTOO` | ثابت |
| `روسبكج_وس_ديتيكت_OS_ديبيان` | `rospkg.os_detect.OS_DEBIAN` | ثابت |
| `روسبكج_وس_ديتيكت_OS_راسبيان` | `rospkg.os_detect.OS_RASPBIAN` | ثابت |
| `روسبكج_وس_ديتيكت_OS_سلاكوار` | `rospkg.os_detect.OS_SLACKWARE` | ثابت |
| `روسبكج_وس_ديتيكت_OS_سيجوين` | `rospkg.os_detect.OS_CYGWIN` | ثابت |
| `روسبكج_وس_ديتيكت_OS_سيلفيشوس` | `rospkg.os_detect.OS_SAILFISHOS` | ثابت |
| `روسبكج_وس_ديتيكت_OS_سينتوس` | `rospkg.os_detect.OS_CENTOS` | ثابت |
| `روسبكج_وس_ديتيكت_OS_فريبسد` | `rospkg.os_detect.OS_FREEBSD` | ثابت |
| `روسبكج_وس_ديتيكت_OS_فونتو` | `rospkg.os_detect.OS_FUNTOO` | ثابت |
| `روسبكج_وس_ديتيكت_OS_فيدورا` | `rospkg.os_detect.OS_FEDORA` | ثابت |
| `روسبكج_وس_ديتيكت_OS_فيدورا_ASAHI` | `rospkg.os_detect.OS_FEDORA_ASAHI` | ثابت |
| `روسبكج_وس_ديتيكت_OS_كليرلينوكس` | `rospkg.os_detect.OS_CLEARLINUX` | ثابت |
| `روسبكج_وس_ديتيكت_OS_لينارو` | `rospkg.os_detect.OS_LINARO` | ثابت |
| `روسبكج_وس_ديتيكت_OS_مانجارو` | `rospkg.os_detect.OS_MANJARO` | ثابت |
| `روسبكج_وس_ديتيكت_OS_نوافذ` | `rospkg.os_detect.OS_WINDOWS` | ثابت |
| `روسبكج_وس_ديتيكت_OS_وبونتو` | `rospkg.os_detect.OS_UBUNTU` | ثابت |
| `روسبكج_وس_ديتيكت_OS_وبينسوس` | `rospkg.os_detect.OS_OPENSUSE` | ثابت |
| `روسبكج_وس_ديتيكت_OS_وبينسوسي13` | `rospkg.os_detect.OS_OPENSUSE13` | ثابت |
| `روسبكج_وس_ديتيكت_OS_وبينيمبيديد` | `rospkg.os_detect.OS_OPENEMBEDDED` | ثابت |
| `روسبكج_وس_ديتيكت_OS_وبينيولير` | `rospkg.os_detect.OS_OPENEULER` | ثابت |
| `روسبكج_وس_ديتيكت_OS_وراكل` | `rospkg.os_detect.OS_ORACLE` | ثابت |
| `روسبكج_وس_ديتيكت_OS_يليمينتاري` | `rospkg.os_detect.OS_ELEMENTARY` | ثابت |
| `روسبكج_وس_ديتيكت_OS_يليمينتاري_OLD` | `rospkg.os_detect.OS_ELEMENTARY_OLD` | ثابت |
| `روسبكج_وس_ديتيكت_OS_يوليروس` | `rospkg.os_detect.OS_EULEROS` | ثابت |
| `روسبكج_ينفيرونمينت_ROS_ETC_DIR` | `rospkg.environment.ROS_ETC_DIR` | ثابت |
| `روسبكج_ينفيرونمينت_ROS_HOME` | `rospkg.environment.ROS_HOME` | ثابت |
| `روسبكج_ينفيرونمينت_ROS_LOG_DIR` | `rospkg.environment.ROS_LOG_DIR` | ثابت |
| `روسبكج_ينفيرونمينت_ROS_ROOT` | `rospkg.environment.ROS_ROOT` | ثابت |
| `روسبكج_ينفيرونمينت_ROS_TEST_ريسولتس_DIR` | `rospkg.environment.ROS_TEST_RESULTS_DIR` | ثابت |
| `روسبكج_ينفيرونمينت_ROS_باكاج_PATH` | `rospkg.environment.ROS_PACKAGE_PATH` | ثابت |
