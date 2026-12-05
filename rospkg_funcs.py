"""مولّد تلقائياً — مكتبة rospkg لـ APL.

مكتبة rospkg للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية rospkg، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ROSPKG_FUNCS = {
    "روسبكج_ديسترو_بزر_إعداد": "rospkg.distro.BzrConfig",
    "روسبكج_ديسترو_جلب_فكس_كونفيجس": "rospkg.distro.get_vcs_configs",
    "روسبكج_ديسترو_جيت_إعداد": "rospkg.distro.GitConfig",
    "روسبكج_ديسترو_حمّل_ديسترو": "rospkg.distro.load_distro",
    "روسبكج_ديسترو_حمّل_فكس_إعداد": "rospkg.distro.load_vcs_config",
    "روسبكج_ديسترو_دفكس_إعداد": "rospkg.distro.DvcsConfig",
    "روسبكج_ديسترو_دفكس_إعداد_جلب_برانتش": "rospkg.distro.DvcsConfig.get_branch",
    "روسبكج_ديسترو_دفكس_إعداد_حمّل": "rospkg.distro.DvcsConfig.load",
    "روسبكج_ديسترو_ديسترو": "rospkg.distro.Distro",
    "روسبكج_ديسترو_ديسترو_إلى_روسينستال": "rospkg.distro.distro_to_rosinstall",
    "روسبكج_ديسترو_ديسترو_جلب_ستاكس": "rospkg.distro.Distro.get_stacks",
    "روسبكج_ديسترو_ديسترو_ستاك": "rospkg.distro.DistroStack",
    "روسبكج_ديسترو_ديسترو_وري": "rospkg.distro.distro_uri",
    "روسبكج_ديسترو_سفن_إعداد": "rospkg.distro.SvnConfig",
    "روسبكج_ديسترو_سفن_إعداد_جلب_برانتش": "rospkg.distro.SvnConfig.get_branch",
    "روسبكج_ديسترو_سفن_إعداد_حمّل": "rospkg.distro.SvnConfig.load",
    "روسبكج_ديسترو_فاريانت": "rospkg.distro.Variant",
    "روسبكج_ديسترو_فاريانت_جلب_ستاك_ناميس": "rospkg.distro.Variant.get_stack_names",
    "روسبكج_ديسترو_فكس_إعداد": "rospkg.distro.VcsConfig",
    "روسبكج_ديسترو_فكس_إعداد_إلى_روسينستال": "rospkg.distro.VcsConfig.to_rosinstall",
    "روسبكج_ديسترو_فكس_إعداد_جلب_برانتش": "rospkg.distro.VcsConfig.get_branch",
    "روسبكج_ديسترو_فكس_إعداد_حمّل": "rospkg.distro.VcsConfig.load",
    "روسبكج_ديسترو_كورينت_ديسترو_كودينام": "rospkg.distro.current_distro_codename",
    "روسبكج_ديسترو_هج_إعداد": "rospkg.distro.HgConfig",
    "روسبكج_ديسترو_يكسباند_رول": "rospkg.distro.expand_rule",
    "روسبكج_ديسترو_ينفاليد_ديسترو": "rospkg.distro.InvalidDistro",
    "روسبكج_روسباك_جلب_باكاج_اسم": "rospkg.rospack.get_package_name",
    "روسبكج_روسباك_جلب_ستاك_فيرسيون_حسب_دير": "rospkg.rospack.get_stack_version_by_dir",
    "روسبكج_روسباك_روس_باك": "rospkg.rospack.RosPack",
    "روسبكج_روسباك_روس_باك_جلب_روسديبس": "rospkg.rospack.RosPack.get_rosdeps",
    "روسبكج_روسباك_روس_باك_ستاك_من": "rospkg.rospack.RosPack.stack_of",
    "روسبكج_روسباك_روس_ستاك": "rospkg.rospack.RosStack",
    "روسبكج_روسباك_روس_ستاك_باكاجيس_من": "rospkg.rospack.RosStack.packages_of",
    "روسبكج_روسباك_روس_ستاك_جلب_ستاك_فيرسيون": "rospkg.rospack.RosStack.get_stack_version",
    "روسبكج_روسباك_قائمة_حسب_مسار": "rospkg.rospack.list_by_path",
    "روسبكج_روسباك_مانيفيست_ماناجير": "rospkg.rospack.ManifestManager",
    "روسبكج_روسباك_مانيفيست_ماناجير_جلب_ديبيندس": "rospkg.rospack.ManifestManager.get_depends",
    "روسبكج_روسباك_مانيفيست_ماناجير_جلب_ديبيندس_عند": "rospkg.rospack.ManifestManager.get_depends_on",
    "روسبكج_روسباك_مانيفيست_ماناجير_جلب_روس_باثس": "rospkg.rospack.ManifestManager.get_ros_paths",
    "روسبكج_روسباك_مانيفيست_ماناجير_جلب_كوستوم_ذاكرة_مؤقتة": "rospkg.rospack.ManifestManager.get_custom_cache",
    "روسبكج_روسباك_مانيفيست_ماناجير_جلب_مانيفيست": "rospkg.rospack.ManifestManager.get_manifest",
    "روسبكج_روسباك_مانيفيست_ماناجير_جلب_مسار": "rospkg.rospack.ManifestManager.get_path",
    "روسبكج_روسباك_مانيفيست_ماناجير_جلب_ينستانك": "rospkg.rospack.ManifestManager.get_instance",
    "روسبكج_روسباك_مانيفيست_ماناجير_ضبط_كوستوم_ذاكرة_مؤقتة": "rospkg.rospack.ManifestManager.set_custom_cache",
    "روسبكج_روسباك_مانيفيست_ماناجير_قائمة": "rospkg.rospack.ManifestManager.list",
    "روسبكج_روسباك_يكسباند_إلى_باكاجيس": "rospkg.rospack.expand_to_packages",
    "روسبكج_روسفيرسيون_برينت_ويثاوت_نيولين": "rospkg.rosversion.print_without_newline",
    "روسبكج_روسفيرسيون_جلب_ديسترو_اسم_فروم_روسكور": "rospkg.rosversion.get_distro_name_from_roscore",
    "روسبكج_روسفيرسيون_جلب_فيرسيون_فروم_باكاج_اسم": "rospkg.rosversion.get_version_from_package_name",
    "روسبكج_روسفيرسيون_مين": "rospkg.rosversion.main",
    "روسبكج_ستاك_بارس_ستاك": "rospkg.stack.parse_stack",
    "روسبكج_ستاك_بارس_ستاك_ملف": "rospkg.stack.parse_stack_file",
    "روسبكج_ستاك_ستاك": "rospkg.stack.Stack",
    "روسبكج_ستاك_ينفاليد_ستاك": "rospkg.stack.InvalidStack",
    "روسبكج_كومون_ريساورك_نوت_فاوند": "rospkg.common.ResourceNotFound",
    "روسبكج_مانيفيست_بارس_مانيفيست": "rospkg.manifest.parse_manifest",
    "روسبكج_مانيفيست_بارس_مانيفيست_ملف": "rospkg.manifest.parse_manifest_file",
    "روسبكج_مانيفيست_بلاتفورم": "rospkg.manifest.Platform",
    "روسبكج_مانيفيست_ديبيند": "rospkg.manifest.Depend",
    "روسبكج_مانيفيست_روس_ديب": "rospkg.manifest.RosDep",
    "روسبكج_مانيفيست_مانيفيست": "rospkg.manifest.Manifest",
    "روسبكج_مانيفيست_مانيفيست_جلب_يكسبورت": "rospkg.manifest.Manifest.get_export",
    "روسبكج_مانيفيست_يكسبورت": "rospkg.manifest.Export",
    "روسبكج_مانيفيست_يكسبورت_جلب": "rospkg.manifest.Export.get",
    "روسبكج_مانيفيست_ينفاليد_مانيفيست": "rospkg.manifest.InvalidManifest",
    "روسبكج_وس_ديتيكت_OSX": "rospkg.os_detect.OSX",
    "روسبكج_وس_ديتيكت_OSX_جلب_فيرسيون": "rospkg.os_detect.OSX.get_version",
    "روسبكج_وس_ديتيكت_OSX_جلب_كودينام": "rospkg.os_detect.OSX.get_codename",
    "روسبكج_وس_ديتيكت_OSX_هل_وس": "rospkg.os_detect.OSX.is_os",
    "روسبكج_وس_ديتيكت_QNX": "rospkg.os_detect.QNX",
    "روسبكج_وس_ديتيكت_QNX_جلب_فيرسيون": "rospkg.os_detect.QNX.get_version",
    "روسبكج_وس_ديتيكت_QNX_جلب_كودينام": "rospkg.os_detect.QNX.get_codename",
    "روسبكج_وس_ديتيكت_QNX_هل_وس": "rospkg.os_detect.QNX.is_os",
    "روسبكج_وس_ديتيكت_ارتش": "rospkg.os_detect.Arch",
    "روسبكج_وس_ديتيكت_ارتش_جلب_فيرسيون": "rospkg.os_detect.Arch.get_version",
    "روسبكج_وس_ديتيكت_ارتش_جلب_كودينام": "rospkg.os_detect.Arch.get_codename",
    "روسبكج_وس_ديتيكت_ارتش_هل_وس": "rospkg.os_detect.Arch.is_os",
    "روسبكج_وس_ديتيكت_افتح_سوس": "rospkg.os_detect.OpenSuse",
    "روسبكج_وس_ديتيكت_افتح_سوس_جلب_فيرسيون": "rospkg.os_detect.OpenSuse.get_version",
    "روسبكج_وس_ديتيكت_افتح_سوس_جلب_كودينام": "rospkg.os_detect.OpenSuse.get_codename",
    "روسبكج_وس_ديتيكت_افتح_سوس_هل_وس": "rospkg.os_detect.OpenSuse.is_os",
    "روسبكج_وس_ديتيكت_افتح_يمبيديد": "rospkg.os_detect.OpenEmbedded",
    "روسبكج_وس_ديتيكت_افتح_يمبيديد_جلب_فيرسيون": "rospkg.os_detect.OpenEmbedded.get_version",
    "روسبكج_وس_ديتيكت_افتح_يمبيديد_جلب_كودينام": "rospkg.os_detect.OpenEmbedded.get_codename",
    "روسبكج_وس_ديتيكت_افتح_يمبيديد_هل_وس": "rospkg.os_detect.OpenEmbedded.is_os",
    "روسبكج_وس_ديتيكت_اقرأ_وس_ريليس": "rospkg.os_detect.read_os_release",
    "روسبكج_وس_ديتيكت_اقرأ_يسوي": "rospkg.os_detect.read_issue",
    "روسبكج_وس_ديتيكت_جينتو": "rospkg.os_detect.Gentoo",
    "روسبكج_وس_ديتيكت_جينتو_جلب_فيرسيون": "rospkg.os_detect.Gentoo.get_version",
    "روسبكج_وس_ديتيكت_جينتو_جلب_كودينام": "rospkg.os_detect.Gentoo.get_codename",
    "روسبكج_وس_ديتيكت_جينتو_هل_وس": "rospkg.os_detect.Gentoo.is_os",
    "روسبكج_وس_ديتيكت_ديبيان": "rospkg.os_detect.Debian",
    "روسبكج_وس_ديتيكت_ديبيان_جلب_كودينام": "rospkg.os_detect.Debian.get_codename",
    "روسبكج_وس_ديتيكت_سلاكوار": "rospkg.os_detect.Slackware",
    "روسبكج_وس_ديتيكت_سلاكوار_جلب_فيرسيون": "rospkg.os_detect.Slackware.get_version",
    "روسبكج_وس_ديتيكت_سلاكوار_جلب_كودينام": "rospkg.os_detect.Slackware.get_codename",
    "روسبكج_وس_ديتيكت_سلاكوار_هل_وس": "rospkg.os_detect.Slackware.is_os",
    "روسبكج_وس_ديتيكت_سيجوين": "rospkg.os_detect.Cygwin",
    "روسبكج_وس_ديتيكت_سيجوين_جلب_فيرسيون": "rospkg.os_detect.Cygwin.get_version",
    "روسبكج_وس_ديتيكت_سيجوين_جلب_كودينام": "rospkg.os_detect.Cygwin.get_codename",
    "روسبكج_وس_ديتيكت_سيجوين_هل_وس": "rospkg.os_detect.Cygwin.is_os",
    "روسبكج_وس_ديتيكت_فدو_ديتيكت": "rospkg.os_detect.FdoDetect",
    "روسبكج_وس_ديتيكت_فدو_ديتيكت_جلب_فيرسيون": "rospkg.os_detect.FdoDetect.get_version",
    "روسبكج_وس_ديتيكت_فدو_ديتيكت_جلب_كودينام": "rospkg.os_detect.FdoDetect.get_codename",
    "روسبكج_وس_ديتيكت_فدو_ديتيكت_هل_وس": "rospkg.os_detect.FdoDetect.is_os",
    "روسبكج_وس_ديتيكت_فري_BSD": "rospkg.os_detect.FreeBSD",
    "روسبكج_وس_ديتيكت_فري_BSD_جلب_فيرسيون": "rospkg.os_detect.FreeBSD.get_version",
    "روسبكج_وس_ديتيكت_فري_BSD_جلب_كودينام": "rospkg.os_detect.FreeBSD.get_codename",
    "روسبكج_وس_ديتيكت_فري_BSD_هل_وس": "rospkg.os_detect.FreeBSD.is_os",
    "روسبكج_وس_ديتيكت_فونتو": "rospkg.os_detect.Funtoo",
    "روسبكج_وس_ديتيكت_فونتو_هل_وس": "rospkg.os_detect.Funtoo.is_os",
    "روسبكج_وس_ديتيكت_كوندا": "rospkg.os_detect.Conda",
    "روسبكج_وس_ديتيكت_كوندا_جلب_فيرسيون": "rospkg.os_detect.Conda.get_version",
    "روسبكج_وس_ديتيكت_كوندا_جلب_كودينام": "rospkg.os_detect.Conda.get_codename",
    "روسبكج_وس_ديتيكت_كوندا_هل_وس": "rospkg.os_detect.Conda.is_os",
    "روسبكج_وس_ديتيكت_لسب_ديتيكت": "rospkg.os_detect.LsbDetect",
    "روسبكج_وس_ديتيكت_لسب_ديتيكت_جلب_فيرسيون": "rospkg.os_detect.LsbDetect.get_version",
    "روسبكج_وس_ديتيكت_لسب_ديتيكت_جلب_كودينام": "rospkg.os_detect.LsbDetect.get_codename",
    "روسبكج_وس_ديتيكت_لسب_ديتيكت_هل_وس": "rospkg.os_detect.LsbDetect.is_os",
    "روسبكج_وس_ديتيكت_مانجارو": "rospkg.os_detect.Manjaro",
    "روسبكج_وس_ديتيكت_نوافذ": "rospkg.os_detect.Windows",
    "روسبكج_وس_ديتيكت_نوافذ_جلب_فيرسيون": "rospkg.os_detect.Windows.get_version",
    "روسبكج_وس_ديتيكت_نوافذ_جلب_كودينام": "rospkg.os_detect.Windows.get_codename",
    "روسبكج_وس_ديتيكت_نوافذ_هل_وس": "rospkg.os_detect.Windows.is_os",
    "روسبكج_وس_ديتيكت_وس_ديتيكت": "rospkg.os_detect.OsDetect",
    "روسبكج_وس_ديتيكت_وس_ديتيكت_أضف_ديتيكتور": "rospkg.os_detect.OsDetect.add_detector",
    "روسبكج_وس_ديتيكت_وس_ديتيكت_جلب_اسم": "rospkg.os_detect.OsDetect.get_name",
    "روسبكج_وس_ديتيكت_وس_ديتيكت_جلب_ديتيكتور": "rospkg.os_detect.OsDetect.get_detector",
    "روسبكج_وس_ديتيكت_وس_ديتيكت_جلب_فيرسيون": "rospkg.os_detect.OsDetect.get_version",
    "روسبكج_وس_ديتيكت_وس_ديتيكت_جلب_كودينام": "rospkg.os_detect.OsDetect.get_codename",
    "روسبكج_وس_ديتيكت_وس_ديتيكت_ديتيكت_وس": "rospkg.os_detect.OsDetect.detect_os",
    "روسبكج_وس_ديتيكت_وس_ديتيكت_ريجيستير_افتراضي": "rospkg.os_detect.OsDetect.register_default",
    "روسبكج_وس_ديتيكت_وس_ديتيكتور": "rospkg.os_detect.OsDetector",
    "روسبكج_وس_ديتيكت_وس_ديتيكتور_جلب_فيرسيون": "rospkg.os_detect.OsDetector.get_version",
    "روسبكج_وس_ديتيكت_وس_ديتيكتور_جلب_كودينام": "rospkg.os_detect.OsDetector.get_codename",
    "روسبكج_وس_ديتيكت_وس_ديتيكتور_هل_وس": "rospkg.os_detect.OsDetector.is_os",
    "روسبكج_وس_ديتيكت_وس_نوت_ديتيكتيد": "rospkg.os_detect.OsNotDetected",
    "روسبكج_وس_ديتيكت_ونام_جلب_ماتشين": "rospkg.os_detect.uname_get_machine",
    "روسبكج_ينفيرونمينت_جلب_تيست_ريسولتس_دير": "rospkg.environment.get_test_results_dir",
    "روسبكج_ينفيرونمينت_جلب_روس_باثس": "rospkg.environment.get_ros_paths",
    "روسبكج_ينفيرونمينت_جلب_روس_باكاج_مسار": "rospkg.environment.get_ros_package_path",
    "روسبكج_ينفيرونمينت_جلب_روس_روت": "rospkg.environment.get_ros_root",
    "روسبكج_ينفيرونمينت_جلب_روس_هوم": "rospkg.environment.get_ros_home",
    "روسبكج_ينفيرونمينت_جلب_سجل_دير": "rospkg.environment.get_log_dir",
    "روسبكج_ينفيرونمينت_جلب_يتك_روس_دير": "rospkg.environment.get_etc_ros_dir",
    "روسبكج_ينفيرونمينت_عند_روس_مسار": "rospkg.environment.on_ros_path",
}

ROSPKG_CONSTS = {
    "روسبكج_STACK_FILE": "rospkg.STACK_FILE",
    "روسبكج_ديسترو_تاربال_URI_EVAL": "rospkg.distro.TARBALL_URI_EVAL",
    "روسبكج_ديسترو_تاربال_فيرسيون_EVAL": "rospkg.distro.TARBALL_VERSION_EVAL",
    "روسبكج_روسباك_STACK_FILE": "rospkg.rospack.STACK_FILE",
    "روسبكج_روسباك_باكاج_FILE": "rospkg.rospack.PACKAGE_FILE",
    "روسبكج_روسباك_مانيفيست_FILE": "rospkg.rospack.MANIFEST_FILE",
    "روسبكج_روسفيرسيون_باكاج_FILE": "rospkg.rosversion.PACKAGE_FILE",
    "روسبكج_كومون_ROS_STACK": "rospkg.common.ROS_STACK",
    "روسبكج_كومون_STACK_FILE": "rospkg.common.STACK_FILE",
    "روسبكج_كومون_باكاج_FILE": "rospkg.common.PACKAGE_FILE",
    "روسبكج_كومون_مانيفيست_FILE": "rospkg.common.MANIFEST_FILE",
    "روسبكج_مانيفيست_FILE": "rospkg.MANIFEST_FILE",
    "روسبكج_مانيفيست_STACK_FILE": "rospkg.manifest.STACK_FILE",
    "روسبكج_مانيفيست_باكاج_FILE": "rospkg.manifest.PACKAGE_FILE",
    "روسبكج_مانيفيست_مانيفيست_FILE": "rospkg.manifest.MANIFEST_FILE",
    "روسبكج_وس_ديتيكت_OS_ARCH": "rospkg.os_detect.OS_ARCH",
    "روسبكج_وس_ديتيكت_OS_CONDA": "rospkg.os_detect.OS_CONDA",
    "روسبكج_وس_ديتيكت_OS_MINT": "rospkg.os_detect.OS_MINT",
    "روسبكج_وس_ديتيكت_OS_MX": "rospkg.os_detect.OS_MX",
    "روسبكج_وس_ديتيكت_OS_NEON": "rospkg.os_detect.OS_NEON",
    "روسبكج_وس_ديتيكت_OS_NIXOS": "rospkg.os_detect.OS_NIXOS",
    "روسبكج_وس_ديتيكت_OS_OSX": "rospkg.os_detect.OS_OSX",
    "روسبكج_وس_ديتيكت_OS_POP": "rospkg.os_detect.OS_POP",
    "روسبكج_وس_ديتيكت_OS_QNX": "rospkg.os_detect.OS_QNX",
    "روسبكج_وس_ديتيكت_OS_RHEL": "rospkg.os_detect.OS_RHEL",
    "روسبكج_وس_ديتيكت_OS_ROCKY": "rospkg.os_detect.OS_ROCKY",
    "روسبكج_وس_ديتيكت_OS_SLES": "rospkg.os_detect.OS_SLES",
    "روسبكج_وس_ديتيكت_OS_TIZEN": "rospkg.os_detect.OS_TIZEN",
    "روسبكج_وس_ديتيكت_OS_ZORIN": "rospkg.os_detect.OS_ZORIN",
    "روسبكج_وس_ديتيكت_OS_البين": "rospkg.os_detect.OS_ALPINE",
    "روسبكج_وس_ديتيكت_OS_المالينوكس": "rospkg.os_detect.OS_ALMALINUX",
    "روسبكج_وس_ديتيكت_OS_امازون": "rospkg.os_detect.OS_AMAZON",
    "روسبكج_وس_ديتيكت_OS_بويلدروت": "rospkg.os_detect.OS_BUILDROOT",
    "روسبكج_وس_ديتيكت_OS_جينتو": "rospkg.os_detect.OS_GENTOO",
    "روسبكج_وس_ديتيكت_OS_ديبيان": "rospkg.os_detect.OS_DEBIAN",
    "روسبكج_وس_ديتيكت_OS_راسبيان": "rospkg.os_detect.OS_RASPBIAN",
    "روسبكج_وس_ديتيكت_OS_سلاكوار": "rospkg.os_detect.OS_SLACKWARE",
    "روسبكج_وس_ديتيكت_OS_سيجوين": "rospkg.os_detect.OS_CYGWIN",
    "روسبكج_وس_ديتيكت_OS_سيلفيشوس": "rospkg.os_detect.OS_SAILFISHOS",
    "روسبكج_وس_ديتيكت_OS_سينتوس": "rospkg.os_detect.OS_CENTOS",
    "روسبكج_وس_ديتيكت_OS_فريبسد": "rospkg.os_detect.OS_FREEBSD",
    "روسبكج_وس_ديتيكت_OS_فونتو": "rospkg.os_detect.OS_FUNTOO",
    "روسبكج_وس_ديتيكت_OS_فيدورا": "rospkg.os_detect.OS_FEDORA",
    "روسبكج_وس_ديتيكت_OS_فيدورا_ASAHI": "rospkg.os_detect.OS_FEDORA_ASAHI",
    "روسبكج_وس_ديتيكت_OS_كليرلينوكس": "rospkg.os_detect.OS_CLEARLINUX",
    "روسبكج_وس_ديتيكت_OS_لينارو": "rospkg.os_detect.OS_LINARO",
    "روسبكج_وس_ديتيكت_OS_مانجارو": "rospkg.os_detect.OS_MANJARO",
    "روسبكج_وس_ديتيكت_OS_نوافذ": "rospkg.os_detect.OS_WINDOWS",
    "روسبكج_وس_ديتيكت_OS_وبونتو": "rospkg.os_detect.OS_UBUNTU",
    "روسبكج_وس_ديتيكت_OS_وبينسوس": "rospkg.os_detect.OS_OPENSUSE",
    "روسبكج_وس_ديتيكت_OS_وبينسوسي13": "rospkg.os_detect.OS_OPENSUSE13",
    "روسبكج_وس_ديتيكت_OS_وبينيمبيديد": "rospkg.os_detect.OS_OPENEMBEDDED",
    "روسبكج_وس_ديتيكت_OS_وبينيولير": "rospkg.os_detect.OS_OPENEULER",
    "روسبكج_وس_ديتيكت_OS_وراكل": "rospkg.os_detect.OS_ORACLE",
    "روسبكج_وس_ديتيكت_OS_يليمينتاري": "rospkg.os_detect.OS_ELEMENTARY",
    "روسبكج_وس_ديتيكت_OS_يليمينتاري_OLD": "rospkg.os_detect.OS_ELEMENTARY_OLD",
    "روسبكج_وس_ديتيكت_OS_يوليروس": "rospkg.os_detect.OS_EULEROS",
    "روسبكج_ينفيرونمينت_ROS_ETC_DIR": "rospkg.environment.ROS_ETC_DIR",
    "روسبكج_ينفيرونمينت_ROS_HOME": "rospkg.environment.ROS_HOME",
    "روسبكج_ينفيرونمينت_ROS_LOG_DIR": "rospkg.environment.ROS_LOG_DIR",
    "روسبكج_ينفيرونمينت_ROS_ROOT": "rospkg.environment.ROS_ROOT",
    "روسبكج_ينفيرونمينت_ROS_TEST_ريسولتس_DIR": "rospkg.environment.ROS_TEST_RESULTS_DIR",
    "روسبكج_ينفيرونمينت_ROS_باكاج_PATH": "rospkg.environment.ROS_PACKAGE_PATH",
}

IMPORT_MODULES = ['rospkg', 'rospkg.common', 'rospkg.distro', 'rospkg.environment', 'rospkg.manifest', 'rospkg.os_detect', 'rospkg.rospack', 'rospkg.rosversion', 'rospkg.stack']
IMPORT_CHECK = r"(?<![\w.])(?:rospkg)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ROSPKG_HELP = [
    "# rospkg - مكتبة rospkg للغة APL",
]

_ROSPKG_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _rospkg_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ROSPKG_CONSTS:
        return ROSPKG_CONSTS[word]
    if word in ROSPKG_FUNCS:
        return ROSPKG_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ROSPKG_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ROSPKG_TOKEN.sub(_rospkg_replace, text)
