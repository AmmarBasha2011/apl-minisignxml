Last updated: 2026-12-06

# مكتبة minisignxml للغة APL

مكتبة minisignxml للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `minisignxml`.

## التثبيت

```
عمار مكتبة تحميل minisignxml
```

أو من داخل مشروعك:

```apl
استورد minisignxml
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `minisignxml`، فلازم تكون متسطبة:

```
pip install minisignxml
```

## الكلمات اللي بتضيفها

**48 عنصراً عربياً** (الدوال: 31، الثوابت: 17).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `مينيسيجنكسمل_إعداد_سيجنينج_إعداد` | `minisignxml.config.SigningConfig` | دالة |
| `مينيسيجنكسمل_إعداد_سيجنينج_إعداد_افتراضي` | `minisignxml.config.SigningConfig.default` | دالة |
| `مينيسيجنكسمل_إعداد_فيريفي_إعداد` | `minisignxml.config.VerifyConfig` | دالة |
| `مينيسيجنكسمل_إعداد_فيريفي_إعداد_افتراضي` | `minisignxml.config.VerifyConfig.default` | دالة |
| `مينيسيجنكسمل_سيجن_سيجن` | `minisignxml.sign.sign` | دالة |
| `مينيسيجنكسمل_فيريفي_يكستراكت_فيريفيد_يليمينت` | `minisignxml.verify.extract_verified_element` | دالة |
| `مينيسيجنكسمل_فيريفي_يكستراكت_فيريفيد_يليمينت_اند_سيرتيفيكات` | `minisignxml.verify.extract_verified_element_and_certificate` | دالة |
| `مينيسيجنكسمل_يرورس_سيرتيفيكات_ميسماتش` | `minisignxml.errors.CertificateMismatch` | دالة |
| `مينيسيجنكسمل_يرورس_فيريفيكاتيون_فيليد` | `minisignxml.errors.VerificationFailed` | دالة |
| `مينيسيجنكسمل_يرورس_مولتيبل_يليمينتس_فاوند` | `minisignxml.errors.MultipleElementsFound` | دالة |
| `مينيسيجنكسمل_يرورس_ميني_سيجن_XML_خطأ` | `minisignxml.errors.MiniSignXMLError` | دالة |
| `مينيسيجنكسمل_يرورس_نو_ID_اتريبوت` | `minisignxml.errors.NoIDAttribute` | دالة |
| `مينيسيجنكسمل_يرورس_ونسوبورتيد_الجوريثم` | `minisignxml.errors.UnsupportedAlgorithm` | دالة |
| `مينيسيجنكسمل_يرورس_ونسوبورتيد_هاشير` | `minisignxml.errors.UnsupportedHasher` | دالة |
| `مينيسيجنكسمل_يرورس_يليمينت_نوت_فاوند` | `minisignxml.errors.ElementNotFound` | دالة |
| `مينيسيجنكسمل_ينتيرنال_ناميسباسيس_ماك_ناميسباك` | `minisignxml.internal.namespaces.make_namespace` | دالة |
| `مينيسيجنكسمل_ينتيرنال_وتيلس_أساس_64_بيناري_كونتينت` | `minisignxml.internal.utils.base64_binary_content` | دالة |
| `مينيسيجنكسمل_ينتيرنال_وتيلس_احذف_بريسيرفينج_وهيتيسباك` | `minisignxml.internal.utils.remove_preserving_whitespace` | دالة |
| `مينيسيجنكسمل_ينتيرنال_وتيلس_اسي_ب_64` | `minisignxml.internal.utils.ascii_b64` | دالة |
| `مينيسيجنكسمل_ينتيرنال_وتيلس_بالضبط_واحد` | `minisignxml.internal.utils.exactly_one` | دالة |
| `مينيسيجنكسمل_ينتيرنال_وتيلس_جد_ور_ريس` | `minisignxml.internal.utils.find_or_raise` | دالة |
| `مينيسيجنكسمل_ينتيرنال_وتيلس_جلب_روت` | `minisignxml.internal.utils.get_root` | دالة |
| `مينيسيجنكسمل_ينتيرنال_وتيلس_ديجيست_ميثود_الجوريثم` | `minisignxml.internal.utils.digest_method_algorithm` | دالة |
| `مينيسيجنكسمل_ينتيرنال_وتيلس_ديجيست_ميثود_هاشير` | `minisignxml.internal.utils.digest_method_hasher` | دالة |
| `مينيسيجنكسمل_ينتيرنال_وتيلس_ديسيرياليز_كسمل` | `minisignxml.internal.utils.deserialize_xml` | دالة |
| `مينيسيجنكسمل_ينتيرنال_وتيلس_سيجن` | `minisignxml.internal.utils.sign` | دالة |
| `مينيسيجنكسمل_ينتيرنال_وتيلس_سيجناتور_ميثود_الجوريثم` | `minisignxml.internal.utils.signature_method_algorithm` | دالة |
| `مينيسيجنكسمل_ينتيرنال_وتيلس_سيجناتور_ميثود_هاشير` | `minisignxml.internal.utils.signature_method_hasher` | دالة |
| `مينيسيجنكسمل_ينتيرنال_وتيلس_سيرياليز_كسمل` | `minisignxml.internal.utils.serialize_xml` | دالة |
| `مينيسيجنكسمل_ينتيرنال_وتيلس_فيريفي` | `minisignxml.internal.utils.verify` | دالة |
| `مينيسيجنكسمل_ينتيرنال_وتيلس_هاش_ديجيست` | `minisignxml.internal.utils.hash_digest` | دالة |
| `مينيسيجنكسمل_سيجن_XML_EXC_C14N` | `minisignxml.sign.XML_EXC_C14N` | ثابت |
| `مينيسيجنكسمل_سيجن_كسملدسيج_ينفيلوبيد_سيجناتور` | `minisignxml.sign.XMLDSIG_ENVELOPED_SIGNATURE` | ثابت |
| `مينيسيجنكسمل_فيريفي_XML_EXC_C14N` | `minisignxml.verify.XML_EXC_C14N` | ثابت |
| `مينيسيجنكسمل_فيريفي_كسملدسيج_ينفيلوبيد_سيجناتور` | `minisignxml.verify.XMLDSIG_ENVELOPED_SIGNATURE` | ثابت |
| `مينيسيجنكسمل_ينتيرنال_كونستانتس_XML_EXC_C14N` | `minisignxml.internal.constants.XML_EXC_C14N` | ثابت |
| `مينيسيجنكسمل_ينتيرنال_كونستانتس_كسملدسيج` | `minisignxml.internal.constants.XMLDSIG` | ثابت |
| `مينيسيجنكسمل_ينتيرنال_كونستانتس_كسملدسيج_RSA_SHA1` | `minisignxml.internal.constants.XMLDSIG_RSA_SHA1` | ثابت |
| `مينيسيجنكسمل_ينتيرنال_كونستانتس_كسملدسيج_RSA_شا256` | `minisignxml.internal.constants.XMLDSIG_RSA_SHA256` | ثابت |
| `مينيسيجنكسمل_ينتيرنال_كونستانتس_كسملدسيج_SHA1` | `minisignxml.internal.constants.XMLDSIG_SHA1` | ثابت |
| `مينيسيجنكسمل_ينتيرنال_كونستانتس_كسملدسيج_ينفيلوبيد_سيجناتور` | `minisignxml.internal.constants.XMLDSIG_ENVELOPED_SIGNATURE` | ثابت |
| `مينيسيجنكسمل_ينتيرنال_كونستانتس_كسملينك_شا256` | `minisignxml.internal.constants.XMLENC_SHA256` | ثابت |
| `مينيسيجنكسمل_ينتيرنال_ناميسباسيس_XML_EXC_C14N` | `minisignxml.internal.namespaces.XML_EXC_C14N` | ثابت |
| `مينيسيجنكسمل_ينتيرنال_ناميسباسيس_كسملدسيج` | `minisignxml.internal.namespaces.XMLDSIG` | ثابت |
| `مينيسيجنكسمل_ينتيرنال_وتيلس_كسملدسيج_RSA_SHA1` | `minisignxml.internal.utils.XMLDSIG_RSA_SHA1` | ثابت |
| `مينيسيجنكسمل_ينتيرنال_وتيلس_كسملدسيج_RSA_شا256` | `minisignxml.internal.utils.XMLDSIG_RSA_SHA256` | ثابت |
| `مينيسيجنكسمل_ينتيرنال_وتيلس_كسملدسيج_SHA1` | `minisignxml.internal.utils.XMLDSIG_SHA1` | ثابت |
| `مينيسيجنكسمل_ينتيرنال_وتيلس_كسملينك_شا256` | `minisignxml.internal.utils.XMLENC_SHA256` | ثابت |
