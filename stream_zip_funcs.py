"""مولّد تلقائياً — مكتبة stream_zip لـ APL.

مكتبة stream_zip للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية stream_zip، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

STREAM_ZIP_FUNCS = {
    "تدفق_اضمم_CRC_32_ينتيجريتي_خطأ": "stream_zip.CRC32IntegrityError",
    "تدفق_اضمم_اسم_طول_وفيرفلو_خطأ": "stream_zip.NameLengthOverflowError",
    "تدفق_اضمم_اسينك_تدفق_اضمم": "stream_zip.async_stream_zip",
    "تدفق_اضمم_اضمم_خطأ": "stream_zip.ZipError",
    "تدفق_اضمم_اضمم_قيمة_خطأ": "stream_zip.ZipValueError",
    "تدفق_اضمم_اضمم_وفيرفلو_خطأ": "stream_zip.ZipOverflowError",
    "تدفق_اضمم_اضمم_ينتيجريتي_خطأ": "stream_zip.ZipIntegrityError",
    "تدفق_اضمم_تدفق_اضمم": "stream_zip.stream_zip",
    "تدفق_اضمم_سينترال_ديريكتوري_حجم_وفيرفلو_خطأ": "stream_zip.CentralDirectorySizeOverflowError",
    "تدفق_اضمم_سينترال_ديريكتوري_رقم_من_ينتريس_وفيرفلو_خطأ": "stream_zip.CentralDirectoryNumberOfEntriesOverflowError",
    "تدفق_اضمم_كومبريسيد_حجم_وفيرفلو_خطأ": "stream_zip.CompressedSizeOverflowError",
    "تدفق_اضمم_ميثود": "stream_zip.Method",
    "تدفق_اضمم_وفسيت_وفيرفلو_خطأ": "stream_zip.OffsetOverflowError",
    "تدفق_اضمم_ونكومبريسيد_حجم_وفيرفلو_خطأ": "stream_zip.UncompressedSizeOverflowError",
    "تدفق_اضمم_ونكومبريسيد_حجم_ينتيجريتي_خطأ": "stream_zip.UncompressedSizeIntegrityError",
}

STREAM_ZIP_CONSTS = {
}

IMPORT_MODULES = ['stream_zip']
IMPORT_CHECK = r"(?<![\w.])(?:stream_zip)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

STREAM_ZIP_HELP = [
    "# stream_zip - مكتبة stream_zip للغة APL",
]

_STREAM_ZIP_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _stream_zip_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in STREAM_ZIP_CONSTS:
        return STREAM_ZIP_CONSTS[word]
    if word in STREAM_ZIP_FUNCS:
        return STREAM_ZIP_FUNCS[word] + (open_paren or "")
    return match.group(0)


def STREAM_ZIP_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _STREAM_ZIP_TOKEN.sub(_stream_zip_replace, text)
