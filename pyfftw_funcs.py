"""مولّد تلقائياً — مكتبة pyfftw لـ APL.

مكتبة pyfftw للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pyfftw، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYFFTW_FUNCS = {
    "بيفتو_بيفتو_FFTW": "pyfftw.pyfftw.FFTW",
    "بيفتو_بيفتو_FFTW_جلب_اوتبوت_اري": "pyfftw.pyfftw.FFTW.get_output_array",
    "بيفتو_بيفتو_FFTW_جلب_ينبوت_اري": "pyfftw.pyfftw.FFTW.get_input_array",
    "بيفتو_بيفتو_FFTW_حدّث_اريس": "pyfftw.pyfftw.FFTW.update_arrays",
    "بيفتو_بيفتو_FFTW_يكسيكوت": "pyfftw.pyfftw.FFTW.execute",
    "بيفتو_ينتيرفاسيس_ذاكرة_مؤقتة_ديسابل": "pyfftw.interfaces.cache.disable",
    "بيفتو_ينتيرفاسيس_ذاكرة_مؤقتة_ذاكرة_مؤقتة_خطأ": "pyfftw.interfaces.cache.CacheError",
    "بيفتو_ينتيرفاسيس_ذاكرة_مؤقتة_ضبط_كيباليف_وقت": "pyfftw.interfaces.cache.set_keepalive_time",
    "بيفتو_ينتيرفاسيس_ذاكرة_مؤقتة_هل_ينابليد": "pyfftw.interfaces.cache.is_enabled",
    "بيفتو_ينتيرفاسيس_ذاكرة_مؤقتة_ينابل": "pyfftw.interfaces.cache.enable",
    "بيفتو_ينتيرفاسيس_سيبي_فت_دست": "pyfftw.interfaces.scipy_fft.dst",
    "بيفتو_ينتيرفاسيس_سيبي_فت_دستن": "pyfftw.interfaces.scipy_fft.dstn",
    "بيفتو_ينتيرفاسيس_سيبي_فت_دكت": "pyfftw.interfaces.scipy_fft.dct",
    "بيفتو_ينتيرفاسيس_سيبي_فت_دكتن": "pyfftw.interfaces.scipy_fft.dctn",
    "بيفتو_ينتيرفاسيس_سيبي_فت_رفت": "pyfftw.interfaces.scipy_fft.rfft",
    "بيفتو_ينتيرفاسيس_سيبي_فت_رفت_2": "pyfftw.interfaces.scipy_fft.rfft2",
    "بيفتو_ينتيرفاسيس_سيبي_فت_رفتن": "pyfftw.interfaces.scipy_fft.rfftn",
    "بيفتو_ينتيرفاسيس_سيبي_فت_فت": "pyfftw.interfaces.scipy_fft.fft",
    "بيفتو_ينتيرفاسيس_سيبي_فت_فت_2": "pyfftw.interfaces.scipy_fft.fft2",
    "بيفتو_ينتيرفاسيس_سيبي_فت_فتن": "pyfftw.interfaces.scipy_fft.fftn",
    "بيفتو_ينتيرفاسيس_سيبي_فت_هفت": "pyfftw.interfaces.scipy_fft.hfft",
    "بيفتو_ينتيرفاسيس_سيبي_فت_يدست": "pyfftw.interfaces.scipy_fft.idst",
    "بيفتو_ينتيرفاسيس_سيبي_فت_يدستن": "pyfftw.interfaces.scipy_fft.idstn",
    "بيفتو_ينتيرفاسيس_سيبي_فت_يدكت": "pyfftw.interfaces.scipy_fft.idct",
    "بيفتو_ينتيرفاسيس_سيبي_فت_يدكتن": "pyfftw.interfaces.scipy_fft.idctn",
    "بيفتو_ينتيرفاسيس_سيبي_فت_يرفت": "pyfftw.interfaces.scipy_fft.irfft",
    "بيفتو_ينتيرفاسيس_سيبي_فت_يرفت_2": "pyfftw.interfaces.scipy_fft.irfft2",
    "بيفتو_ينتيرفاسيس_سيبي_فت_يرفتن": "pyfftw.interfaces.scipy_fft.irfftn",
    "بيفتو_ينتيرفاسيس_سيبي_فت_يفت": "pyfftw.interfaces.scipy_fft.ifft",
    "بيفتو_ينتيرفاسيس_سيبي_فت_يفت_2": "pyfftw.interfaces.scipy_fft.ifft2",
    "بيفتو_ينتيرفاسيس_سيبي_فت_يفتن": "pyfftw.interfaces.scipy_fft.ifftn",
    "بيفتو_ينتيرفاسيس_سيبي_فت_يهفت": "pyfftw.interfaces.scipy_fft.ihfft",
    "بيفتو_ينتيرفاسيس_سيبي_فتباك_دست": "pyfftw.interfaces.scipy_fftpack.dst",
    "بيفتو_ينتيرفاسيس_سيبي_فتباك_دستن": "pyfftw.interfaces.scipy_fftpack.dstn",
    "بيفتو_ينتيرفاسيس_سيبي_فتباك_دكت": "pyfftw.interfaces.scipy_fftpack.dct",
    "بيفتو_ينتيرفاسيس_سيبي_فتباك_دكتن": "pyfftw.interfaces.scipy_fftpack.dctn",
    "بيفتو_ينتيرفاسيس_سيبي_فتباك_رفت": "pyfftw.interfaces.scipy_fftpack.rfft",
    "بيفتو_ينتيرفاسيس_سيبي_فتباك_فت": "pyfftw.interfaces.scipy_fftpack.fft",
    "بيفتو_ينتيرفاسيس_سيبي_فتباك_فت_2": "pyfftw.interfaces.scipy_fftpack.fft2",
    "بيفتو_ينتيرفاسيس_سيبي_فتباك_فتن": "pyfftw.interfaces.scipy_fftpack.fftn",
    "بيفتو_ينتيرفاسيس_سيبي_فتباك_يدست": "pyfftw.interfaces.scipy_fftpack.idst",
    "بيفتو_ينتيرفاسيس_سيبي_فتباك_يدستن": "pyfftw.interfaces.scipy_fftpack.idstn",
    "بيفتو_ينتيرفاسيس_سيبي_فتباك_يدكت": "pyfftw.interfaces.scipy_fftpack.idct",
    "بيفتو_ينتيرفاسيس_سيبي_فتباك_يدكتن": "pyfftw.interfaces.scipy_fftpack.idctn",
    "بيفتو_ينتيرفاسيس_سيبي_فتباك_يرفت": "pyfftw.interfaces.scipy_fftpack.irfft",
    "بيفتو_ينتيرفاسيس_سيبي_فتباك_يفت": "pyfftw.interfaces.scipy_fftpack.ifft",
    "بيفتو_ينتيرفاسيس_سيبي_فتباك_يفت_2": "pyfftw.interfaces.scipy_fftpack.ifft2",
    "بيفتو_ينتيرفاسيس_سيبي_فتباك_يفتن": "pyfftw.interfaces.scipy_fftpack.ifftn",
    "بيفتو_ينتيرفاسيس_نومبي_فت_رفت": "pyfftw.interfaces.numpy_fft.rfft",
    "بيفتو_ينتيرفاسيس_نومبي_فت_رفت_2": "pyfftw.interfaces.numpy_fft.rfft2",
    "بيفتو_ينتيرفاسيس_نومبي_فت_رفتن": "pyfftw.interfaces.numpy_fft.rfftn",
    "بيفتو_ينتيرفاسيس_نومبي_فت_فت": "pyfftw.interfaces.numpy_fft.fft",
    "بيفتو_ينتيرفاسيس_نومبي_فت_فت_2": "pyfftw.interfaces.numpy_fft.fft2",
    "بيفتو_ينتيرفاسيس_نومبي_فت_فتن": "pyfftw.interfaces.numpy_fft.fftn",
    "بيفتو_ينتيرفاسيس_نومبي_فت_هفت": "pyfftw.interfaces.numpy_fft.hfft",
    "بيفتو_ينتيرفاسيس_نومبي_فت_يرفت": "pyfftw.interfaces.numpy_fft.irfft",
    "بيفتو_ينتيرفاسيس_نومبي_فت_يرفت_2": "pyfftw.interfaces.numpy_fft.irfft2",
    "بيفتو_ينتيرفاسيس_نومبي_فت_يرفتن": "pyfftw.interfaces.numpy_fft.irfftn",
    "بيفتو_ينتيرفاسيس_نومبي_فت_يفت": "pyfftw.interfaces.numpy_fft.ifft",
    "بيفتو_ينتيرفاسيس_نومبي_فت_يفت_2": "pyfftw.interfaces.numpy_fft.ifft2",
    "بيفتو_ينتيرفاسيس_نومبي_فت_يفتن": "pyfftw.interfaces.numpy_fft.ifftn",
    "بيفتو_ينتيرفاسيس_نومبي_فت_يهفت": "pyfftw.interfaces.numpy_fft.ihfft",
}

PYFFTW_CONSTS = {
    "بيفتو_إعداد_NUM_ثريدس": "pyfftw.config.NUM_THREADS",
    "بيفتو_إعداد_بلانير_يفورت": "pyfftw.config.PLANNER_EFFORT",
}

IMPORT_MODULES = ['pyfftw', 'pyfftw.builders.builders', 'pyfftw.config', 'pyfftw.interfaces.cache', 'pyfftw.interfaces.numpy_fft', 'pyfftw.interfaces.scipy_fft', 'pyfftw.interfaces.scipy_fftpack', 'pyfftw.pyfftw']
IMPORT_CHECK = r"(?<![\w.])(?:pyfftw)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYFFTW_HELP = [
    "# pyfftw - مكتبة pyfftw للغة APL",
]

_PYFFTW_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pyfftw_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYFFTW_CONSTS:
        return PYFFTW_CONSTS[word]
    if word in PYFFTW_FUNCS:
        return PYFFTW_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYFFTW_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYFFTW_TOKEN.sub(_pyfftw_replace, text)
