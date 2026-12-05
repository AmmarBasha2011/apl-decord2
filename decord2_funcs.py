"""مولّد تلقائياً — مكتبة decord2 لـ APL.

مكتبة decord للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية decord، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DECORD2_FUNCS = {
    "ديكورد_أساس_ديكورد_وارنينج": "decord.base.decord_warning",
    "ديكورد_أساس_هل_كل": "decord.base.is_all",
    "ديكورد_اف_ريدير_AV_ريدير": "decord.av_reader.AVReader",
    "ديكورد_اف_ريدير_AV_ريدير_جلب_باتش": "decord.av_reader.AVReader.get_batch",
    "ديكورد_اوديو_ريدير_اوديو_ريدير": "decord.audio_reader.AudioReader",
    "ديكورد_اوديو_ريدير_اوديو_ريدير_أضف_بادينج": "decord.audio_reader.AudioReader.add_padding",
    "ديكورد_اوديو_ريدير_اوديو_ريدير_جلب_باتش": "decord.audio_reader.AudioReader.get_batch",
    "ديكورد_اوديو_ريدير_اوديو_ريدير_جلب_معلومات": "decord.audio_reader.AudioReader.get_info",
    "ديكورد_اوديو_ريدير_اوديو_ريدير_دوراتيون": "decord.audio_reader.AudioReader.duration",
    "ديكورد_بريدج_بريدج_اوت": "decord.bridge.bridge_out",
    "ديكورد_بريدج_بريدج_ين": "decord.bridge.bridge_in",
    "ديكورد_بريدج_تف_إلى_تينسورفلو": "decord.bridge.tf.to_tensorflow",
    "ديكورد_بريدج_تف_تري_يمبورت_تفدل": "decord.bridge.tf.try_import_tfdl",
    "ديكورد_بريدج_تف_فروم_تينسورفلو": "decord.bridge.tf.from_tensorflow",
    "ديكورد_بريدج_تفم_إلى_تفم": "decord.bridge.tvm.to_tvm",
    "ديكورد_بريدج_تفم_تري_يمبورت_تفم": "decord.bridge.tvm.try_import_tvm",
    "ديكورد_بريدج_تفم_فروم_تفم": "decord.bridge.tvm.from_tvm",
    "ديكورد_بريدج_تورتشدل_إلى_تورتش": "decord.bridge.torchdl.to_torch",
    "ديكورد_بريدج_تورتشدل_تري_يمبورت_تورتش": "decord.bridge.torchdl.try_import_torch",
    "ديكورد_بريدج_تورتشدل_فروم_تورتش": "decord.bridge.torchdl.from_torch",
    "ديكورد_بريدج_ريسيت_بريدج": "decord.bridge.reset_bridge",
    "ديكورد_بريدج_ضبط_بريدج": "decord.bridge.set_bridge",
    "ديكورد_بريدج_مكسنيت_إلى_مكسنيت": "decord.bridge.mxnet.to_mxnet",
    "ديكورد_بريدج_مكسنيت_تري_يمبورت_مكسنيت": "decord.bridge.mxnet.try_import_mxnet",
    "ديكورد_بريدج_مكسنيت_فروم_مكسنيت": "decord.bridge.mxnet.from_mxnet",
    "ديكورد_بريدج_وتيلس_تري_يمبورت": "decord.bridge.utils.try_import",
    "ديكورد_بريدج_وس_تفم": "decord.bridge.use_tvm",
    "ديكورد_بريدج_وس_تورتش": "decord.bridge.use_torch",
    "ديكورد_بريدج_وس_تينسورفلو": "decord.bridge.use_tensorflow",
    "ديكورد_بريدج_وس_مكسنيت": "decord.bridge.use_mxnet",
    "ديكورد_تسجيل_ضبط_ليفيل": "decord.logging.set_level",
    "ديكورد_فونكتيون_أساس_بوندليد_فونكتيون": "decord.function.base.BundledFunction",
    "ديكورد_فونكتيون_أساس_بويلتين_فونكتيون": "decord.function.base.BuiltinFunction",
    "ديكورد_فيديو_ريدير_فيديو_ريدير": "decord.video_reader.VideoReader",
    "ديكورد_فيديو_ريدير_فيديو_ريدير_ابحث": "decord.video_reader.VideoReader.seek",
    "ديكورد_فيديو_ريدير_فيديو_ريدير_ابحث_اكورات": "decord.video_reader.VideoReader.seek_accurate",
    "ديكورد_فيديو_ريدير_فيديو_ريدير_التالي": "decord.video_reader.VideoReader.next",
    "ديكورد_فيديو_ريدير_فيديو_ريدير_جلب_افج_فبس": "decord.video_reader.VideoReader.get_avg_fps",
    "ديكورد_فيديو_ريدير_فيديو_ريدير_جلب_باتش": "decord.video_reader.VideoReader.get_batch",
    "ديكورد_فيديو_ريدير_فيديو_ريدير_جلب_فرام_تيميستامب": "decord.video_reader.VideoReader.get_frame_timestamp",
    "ديكورد_فيديو_ريدير_فيديو_ريدير_جلب_مفتاح_ينديسيس": "decord.video_reader.VideoReader.get_key_indices",
    "ديكورد_فيديو_ريدير_فيديو_ريدير_سكيب_فراميس": "decord.video_reader.VideoReader.skip_frames",
    "ديكورد_فيديو_لودير_فيديو_لودير": "decord.video_loader.VideoLoader",
    "ديكورد_فيديو_لودير_فيديو_لودير_التالي": "decord.video_loader.VideoLoader.next",
    "ديكورد_فيديو_لودير_فيديو_لودير_ريسيت": "decord.video_loader.VideoLoader.reset",
    "ديكورد_نداري_ND_اري": "decord.ndarray.NDArray",
    "ديكورد_نداري_اري": "decord.ndarray.array",
    "ديكورد_نداري_جبو": "decord.ndarray.gpu",
    "ديكورد_نداري_زيروكوبي_فروم_نومبي": "decord.ndarray.zerocopy_from_numpy",
    "ديكورد_نداري_كبو": "decord.ndarray.cpu",
}

DECORD2_CONSTS = {
    "ديكورد_ALL": "decord.ALL",
    "ديكورد_أساس_ALL": "decord.base.ALL",
    "ديكورد_تسجيل_DEBUG": "decord.logging.DEBUG",
    "ديكورد_تسجيل_ERROR": "decord.logging.ERROR",
    "ديكورد_تسجيل_FATAL": "decord.logging.FATAL",
    "ديكورد_تسجيل_INFO": "decord.logging.INFO",
    "ديكورد_تسجيل_PANIC": "decord.logging.PANIC",
    "ديكورد_تسجيل_QUIET": "decord.logging.QUIET",
    "ديكورد_تسجيل_TRACE": "decord.logging.TRACE",
    "ديكورد_تسجيل_فيربوس": "decord.logging.VERBOSE",
    "ديكورد_تسجيل_كريتيكال": "decord.logging.CRITICAL",
    "ديكورد_تسجيل_وارنينج": "decord.logging.WARNING",
}

IMPORT_MODULES = ['decord', 'decord.audio_reader', 'decord.av_reader', 'decord.base', 'decord.bridge', 'decord.bridge.mxnet', 'decord.bridge.tf', 'decord.bridge.torchdl', 'decord.bridge.tvm', 'decord.bridge.utils', 'decord.function.base', 'decord.logging', 'decord.ndarray', 'decord.video_loader', 'decord.video_reader']
IMPORT_CHECK = r"(?<![\w.])(?:decord)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DECORD2_HELP = [
    "# decord2 - مكتبة decord للغة APL",
]

_DECORD2_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _decord2_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DECORD2_CONSTS:
        return DECORD2_CONSTS[word]
    if word in DECORD2_FUNCS:
        return DECORD2_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DECORD2_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DECORD2_TOKEN.sub(_decord2_replace, text)
