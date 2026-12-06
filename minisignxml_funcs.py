"""مولّد تلقائياً — مكتبة minisignxml لـ APL.

مكتبة minisignxml للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية minisignxml، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MINISIGNXML_FUNCS = {
    "مينيسيجنكسمل_إعداد_سيجنينج_إعداد": "minisignxml.config.SigningConfig",
    "مينيسيجنكسمل_إعداد_سيجنينج_إعداد_افتراضي": "minisignxml.config.SigningConfig.default",
    "مينيسيجنكسمل_إعداد_فيريفي_إعداد": "minisignxml.config.VerifyConfig",
    "مينيسيجنكسمل_إعداد_فيريفي_إعداد_افتراضي": "minisignxml.config.VerifyConfig.default",
    "مينيسيجنكسمل_سيجن_سيجن": "minisignxml.sign.sign",
    "مينيسيجنكسمل_فيريفي_يكستراكت_فيريفيد_يليمينت": "minisignxml.verify.extract_verified_element",
    "مينيسيجنكسمل_فيريفي_يكستراكت_فيريفيد_يليمينت_اند_سيرتيفيكات": "minisignxml.verify.extract_verified_element_and_certificate",
    "مينيسيجنكسمل_يرورس_سيرتيفيكات_ميسماتش": "minisignxml.errors.CertificateMismatch",
    "مينيسيجنكسمل_يرورس_فيريفيكاتيون_فيليد": "minisignxml.errors.VerificationFailed",
    "مينيسيجنكسمل_يرورس_مولتيبل_يليمينتس_فاوند": "minisignxml.errors.MultipleElementsFound",
    "مينيسيجنكسمل_يرورس_ميني_سيجن_XML_خطأ": "minisignxml.errors.MiniSignXMLError",
    "مينيسيجنكسمل_يرورس_نو_ID_اتريبوت": "minisignxml.errors.NoIDAttribute",
    "مينيسيجنكسمل_يرورس_ونسوبورتيد_الجوريثم": "minisignxml.errors.UnsupportedAlgorithm",
    "مينيسيجنكسمل_يرورس_ونسوبورتيد_هاشير": "minisignxml.errors.UnsupportedHasher",
    "مينيسيجنكسمل_يرورس_يليمينت_نوت_فاوند": "minisignxml.errors.ElementNotFound",
    "مينيسيجنكسمل_ينتيرنال_ناميسباسيس_ماك_ناميسباك": "minisignxml.internal.namespaces.make_namespace",
    "مينيسيجنكسمل_ينتيرنال_وتيلس_أساس_64_بيناري_كونتينت": "minisignxml.internal.utils.base64_binary_content",
    "مينيسيجنكسمل_ينتيرنال_وتيلس_احذف_بريسيرفينج_وهيتيسباك": "minisignxml.internal.utils.remove_preserving_whitespace",
    "مينيسيجنكسمل_ينتيرنال_وتيلس_اسي_ب_64": "minisignxml.internal.utils.ascii_b64",
    "مينيسيجنكسمل_ينتيرنال_وتيلس_بالضبط_واحد": "minisignxml.internal.utils.exactly_one",
    "مينيسيجنكسمل_ينتيرنال_وتيلس_جد_ور_ريس": "minisignxml.internal.utils.find_or_raise",
    "مينيسيجنكسمل_ينتيرنال_وتيلس_جلب_روت": "minisignxml.internal.utils.get_root",
    "مينيسيجنكسمل_ينتيرنال_وتيلس_ديجيست_ميثود_الجوريثم": "minisignxml.internal.utils.digest_method_algorithm",
    "مينيسيجنكسمل_ينتيرنال_وتيلس_ديجيست_ميثود_هاشير": "minisignxml.internal.utils.digest_method_hasher",
    "مينيسيجنكسمل_ينتيرنال_وتيلس_ديسيرياليز_كسمل": "minisignxml.internal.utils.deserialize_xml",
    "مينيسيجنكسمل_ينتيرنال_وتيلس_سيجن": "minisignxml.internal.utils.sign",
    "مينيسيجنكسمل_ينتيرنال_وتيلس_سيجناتور_ميثود_الجوريثم": "minisignxml.internal.utils.signature_method_algorithm",
    "مينيسيجنكسمل_ينتيرنال_وتيلس_سيجناتور_ميثود_هاشير": "minisignxml.internal.utils.signature_method_hasher",
    "مينيسيجنكسمل_ينتيرنال_وتيلس_سيرياليز_كسمل": "minisignxml.internal.utils.serialize_xml",
    "مينيسيجنكسمل_ينتيرنال_وتيلس_فيريفي": "minisignxml.internal.utils.verify",
    "مينيسيجنكسمل_ينتيرنال_وتيلس_هاش_ديجيست": "minisignxml.internal.utils.hash_digest",
}

MINISIGNXML_CONSTS = {
    "مينيسيجنكسمل_سيجن_XML_EXC_C14N": "minisignxml.sign.XML_EXC_C14N",
    "مينيسيجنكسمل_سيجن_كسملدسيج_ينفيلوبيد_سيجناتور": "minisignxml.sign.XMLDSIG_ENVELOPED_SIGNATURE",
    "مينيسيجنكسمل_فيريفي_XML_EXC_C14N": "minisignxml.verify.XML_EXC_C14N",
    "مينيسيجنكسمل_فيريفي_كسملدسيج_ينفيلوبيد_سيجناتور": "minisignxml.verify.XMLDSIG_ENVELOPED_SIGNATURE",
    "مينيسيجنكسمل_ينتيرنال_كونستانتس_XML_EXC_C14N": "minisignxml.internal.constants.XML_EXC_C14N",
    "مينيسيجنكسمل_ينتيرنال_كونستانتس_كسملدسيج": "minisignxml.internal.constants.XMLDSIG",
    "مينيسيجنكسمل_ينتيرنال_كونستانتس_كسملدسيج_RSA_SHA1": "minisignxml.internal.constants.XMLDSIG_RSA_SHA1",
    "مينيسيجنكسمل_ينتيرنال_كونستانتس_كسملدسيج_RSA_شا256": "minisignxml.internal.constants.XMLDSIG_RSA_SHA256",
    "مينيسيجنكسمل_ينتيرنال_كونستانتس_كسملدسيج_SHA1": "minisignxml.internal.constants.XMLDSIG_SHA1",
    "مينيسيجنكسمل_ينتيرنال_كونستانتس_كسملدسيج_ينفيلوبيد_سيجناتور": "minisignxml.internal.constants.XMLDSIG_ENVELOPED_SIGNATURE",
    "مينيسيجنكسمل_ينتيرنال_كونستانتس_كسملينك_شا256": "minisignxml.internal.constants.XMLENC_SHA256",
    "مينيسيجنكسمل_ينتيرنال_ناميسباسيس_XML_EXC_C14N": "minisignxml.internal.namespaces.XML_EXC_C14N",
    "مينيسيجنكسمل_ينتيرنال_ناميسباسيس_كسملدسيج": "minisignxml.internal.namespaces.XMLDSIG",
    "مينيسيجنكسمل_ينتيرنال_وتيلس_كسملدسيج_RSA_SHA1": "minisignxml.internal.utils.XMLDSIG_RSA_SHA1",
    "مينيسيجنكسمل_ينتيرنال_وتيلس_كسملدسيج_RSA_شا256": "minisignxml.internal.utils.XMLDSIG_RSA_SHA256",
    "مينيسيجنكسمل_ينتيرنال_وتيلس_كسملدسيج_SHA1": "minisignxml.internal.utils.XMLDSIG_SHA1",
    "مينيسيجنكسمل_ينتيرنال_وتيلس_كسملينك_شا256": "minisignxml.internal.utils.XMLENC_SHA256",
}

IMPORT_MODULES = ['minisignxml', 'minisignxml.config', 'minisignxml.errors', 'minisignxml.internal.constants', 'minisignxml.internal.namespaces', 'minisignxml.internal.utils', 'minisignxml.sign', 'minisignxml.verify']
IMPORT_CHECK = r"(?<![\w.])(?:minisignxml)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MINISIGNXML_HELP = [
    "# minisignxml - مكتبة minisignxml للغة APL",
]

_MINISIGNXML_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _minisignxml_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MINISIGNXML_CONSTS:
        return MINISIGNXML_CONSTS[word]
    if word in MINISIGNXML_FUNCS:
        return MINISIGNXML_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MINISIGNXML_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MINISIGNXML_TOKEN.sub(_minisignxml_replace, text)
