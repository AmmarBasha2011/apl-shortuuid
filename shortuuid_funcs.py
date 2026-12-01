"""مولّد تلقائياً — مكتبة shortuuid لـ APL.

معرفات قصيرة.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية shortuuid، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SHORTUUID_FUNCS = {
    "شورت_يويد_تيست_شورتويد_ديكودينج_يدج_كاسيس_تيست": "shortuuid.test_shortuuid.DecodingEdgeCasesTest",
    "شورت_يويد_تيست_شورتويد_ديكودينج_يدج_كاسيس_تيست_تيست_ديكود_قاموس": "shortuuid.test_shortuuid.DecodingEdgeCasesTest.test_decode_dict",
    "شورت_يويد_تيست_شورتويد_شورت_UUID_بادينج_تيست": "shortuuid.test_shortuuid.ShortUUIDPaddingTest",
    "شورت_يويد_تيست_شورتويد_شورت_UUID_بادينج_تيست_تيست_بادينج": "shortuuid.test_shortuuid.ShortUUIDPaddingTest.test_padding",
    "شورت_يويد_تيست_شورتويد_شورت_UUID_بادينج_تيست_تيست_ديكودينج": "shortuuid.test_shortuuid.ShortUUIDPaddingTest.test_decoding",
    "شورت_يويد_تيست_شورتويد_شورت_UUID_بادينج_تيست_تيست_كونسيستينسي": "shortuuid.test_shortuuid.ShortUUIDPaddingTest.test_consistency",
    "شورت_يويد_تيست_شورتويد_كلاس_شورت_UUID_تيست": "shortuuid.test_shortuuid.ClassShortUUIDTest",
    "شورت_يويد_تيست_شورتويد_كلاس_شورت_UUID_تيست_تيست_الفابيت": "shortuuid.test_shortuuid.ClassShortUUIDTest.test_alphabet",
    "شورت_يويد_تيست_شورتويد_كلاس_شورت_UUID_تيست_تيست_جينيراتيون": "shortuuid.test_shortuuid.ClassShortUUIDTest.test_generation",
    "شورت_يويد_تيست_شورتويد_كلاس_شورت_UUID_تيست_تيست_ديكودينج": "shortuuid.test_shortuuid.ClassShortUUIDTest.test_decoding",
    "شورت_يويد_تيست_شورتويد_كلاس_شورت_UUID_تيست_تيست_عشوائي": "shortuuid.test_shortuuid.ClassShortUUIDTest.test_random",
    "شورت_يويد_تيست_شورتويد_كلاس_شورت_UUID_تيست_تيست_ينكوديد_طول": "shortuuid.test_shortuuid.ClassShortUUIDTest.test_encoded_length",
    "شورت_يويد_تيست_شورتويد_كلاس_شورت_UUID_تيست_تيست_ينكودينج": "shortuuid.test_shortuuid.ClassShortUUIDTest.test_encoding",
    "شورت_يويد_تيست_شورتويد_كلي_تيست": "shortuuid.test_shortuuid.CliTest",
    "شورت_يويد_تيست_شورتويد_كلي_تيست_تيست_ديكود_كوماند": "shortuuid.test_shortuuid.CliTest.test_decode_command",
    "شورت_يويد_تيست_شورتويد_كلي_تيست_تيست_شورتويد_كوماند_برودوسيس_ويد": "shortuuid.test_shortuuid.CliTest.test_shortuuid_command_produces_uuid",
    "شورت_يويد_تيست_شورتويد_كلي_تيست_تيست_ينكود_كوماند": "shortuuid.test_shortuuid.CliTest.test_encode_command",
    "شورت_يويد_تيست_شورتويد_ليجاسي_شورت_UUID_تيست": "shortuuid.test_shortuuid.LegacyShortUUIDTest",
    "شورت_يويد_تيست_شورتويد_ليجاسي_شورت_UUID_تيست_تيست_الفابيت": "shortuuid.test_shortuuid.LegacyShortUUIDTest.test_alphabet",
    "شورت_يويد_تيست_شورتويد_ليجاسي_شورت_UUID_تيست_تيست_جينيراتيون": "shortuuid.test_shortuuid.LegacyShortUUIDTest.test_generation",
    "شورت_يويد_تيست_شورتويد_ليجاسي_شورت_UUID_تيست_تيست_ديكودينج": "shortuuid.test_shortuuid.LegacyShortUUIDTest.test_decoding",
    "شورت_يويد_تيست_شورتويد_ليجاسي_شورت_UUID_تيست_تيست_عشوائي": "shortuuid.test_shortuuid.LegacyShortUUIDTest.test_random",
    "شورت_يويد_تيست_شورتويد_ليجاسي_شورت_UUID_تيست_تيست_ينكودينج": "shortuuid.test_shortuuid.LegacyShortUUIDTest.test_encoding",
    "شورت_يويد_تيست_شورتويد_ينكودينج_يدج_كاسيس_تيست": "shortuuid.test_shortuuid.EncodingEdgeCasesTest",
    "شورت_يويد_تيست_شورتويد_ينكودينج_يدج_كاسيس_تيست_تيست_ديكود_قاموس": "shortuuid.test_shortuuid.EncodingEdgeCasesTest.test_decode_dict",
    "شورت_يويد_كلي_ديكود_كلي": "shortuuid.cli.decode_cli",
    "شورت_يويد_كلي_كلي": "shortuuid.cli.cli",
    "شورت_يويد_كلي_ينكود_كلي": "shortuuid.cli.encode_cli",
    "شورت_يويد_مين_شورت_UUID": "shortuuid.main.ShortUUID",
    "شورت_يويد_مين_شورت_UUID_جلب_الفابيت": "shortuuid.main.ShortUUID.get_alphabet",
    "شورت_يويد_مين_شورت_UUID_ديكود": "shortuuid.main.ShortUUID.decode",
    "شورت_يويد_مين_شورت_UUID_ضبط_الفابيت": "shortuuid.main.ShortUUID.set_alphabet",
    "شورت_يويد_مين_شورت_UUID_عشوائي": "shortuuid.main.ShortUUID.random",
    "شورت_يويد_مين_شورت_UUID_ويد": "shortuuid.main.ShortUUID.uuid",
    "شورت_يويد_مين_شورت_UUID_ينكود": "shortuuid.main.ShortUUID.encode",
    "شورت_يويد_مين_شورت_UUID_ينكوديد_طول": "shortuuid.main.ShortUUID.encoded_length",
    "شورت_يويد_مين_صحيح_إلى_نص": "shortuuid.main.int_to_string",
    "شورت_يويد_مين_نص_إلى_صحيح": "shortuuid.main.string_to_int",
}

SHORTUUID_CONSTS = {
}

IMPORT_MODULES = ['shortuuid', 'shortuuid.cli', 'shortuuid.main', 'shortuuid.test_shortuuid']
IMPORT_CHECK = r"(?<![\w.])(?:shortuuid)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SHORTUUID_HELP = [
    "# shortuuid - معرفات قصيرة",
]

_SHORTUUID_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _shortuuid_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SHORTUUID_CONSTS:
        return SHORTUUID_CONSTS[word]
    if word in SHORTUUID_FUNCS:
        return SHORTUUID_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SHORTUUID_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SHORTUUID_TOKEN.sub(_shortuuid_replace, text)
