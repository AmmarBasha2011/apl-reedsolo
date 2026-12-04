"""مولّد تلقائياً — مكتبة reedsolo لـ APL.

مكتبة reedsolo للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية reedsolo، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

REEDSOLO_FUNCS = {
    "ريدسولو_RS_كوديك": "reedsolo.RSCodec",
    "ريدسولو_RS_كوديك_تشيك": "reedsolo.RSCodec.check",
    "ريدسولو_RS_كوديك_ديكود": "reedsolo.RSCodec.decode",
    "ريدسولو_RS_كوديك_ماكسيراتا": "reedsolo.RSCodec.maxerrata",
    "ريدسولو_RS_كوديك_مقطع": "reedsolo.RSCodec.chunk",
    "ريدسولو_RS_كوديك_ينكود": "reedsolo.RSCodec.encode",
    "ريدسولو_جد_بريم_بوليس": "reedsolo.find_prime_polys",
    "ريدسولو_جف_أضف": "reedsolo.gf_add",
    "ريدسولو_جف_بو": "reedsolo.gf_pow",
    "ريدسولو_جف_بولي_أضف": "reedsolo.gf_poly_add",
    "ريدسولو_جف_بولي_ديف": "reedsolo.gf_poly_div",
    "ريدسولو_جف_بولي_سكال": "reedsolo.gf_poly_scale",
    "ريدسولو_جف_بولي_سكوار": "reedsolo.gf_poly_square",
    "ريدسولو_جف_بولي_مول": "reedsolo.gf_poly_mul",
    "ريدسولو_جف_بولي_مول_سيمبل": "reedsolo.gf_poly_mul_simple",
    "ريدسولو_جف_بولي_نيج": "reedsolo.gf_poly_neg",
    "ريدسولو_جف_بولي_يفال": "reedsolo.gf_poly_eval",
    "ريدسولو_جف_ديف": "reedsolo.gf_div",
    "ريدسولو_جف_سوب": "reedsolo.gf_sub",
    "ريدسولو_جف_مول": "reedsolo.gf_mul",
    "ريدسولو_جف_مولت_نو_LUT": "reedsolo.gf_mult_noLUT",
    "ريدسولو_جف_مولت_نو_LUT_سلو": "reedsolo.gf_mult_noLUT_slow",
    "ريدسولو_جف_نيج": "reedsolo.gf_neg",
    "ريدسولو_جف_ينفيرس": "reedsolo.gf_inverse",
    "ريدسولو_رس_تشيك": "reedsolo.rs_check",
    "ريدسولو_رس_جد_خطأ_لوكاتور": "reedsolo.rs_find_error_locator",
    "ريدسولو_رس_جد_خطأ_يفالواتور": "reedsolo.rs_find_error_evaluator",
    "ريدسولو_رس_جد_يراتا_لوكاتور": "reedsolo.rs_find_errata_locator",
    "ريدسولو_رس_جد_يرورس": "reedsolo.rs_find_errors",
    "ريدسولو_رس_جينيراتور_بولي": "reedsolo.rs_generator_poly",
    "ريدسولو_رس_جينيراتور_بولي_كل": "reedsolo.rs_generator_poly_all",
    "ريدسولو_رس_سيمبل_ينكود_مسج": "reedsolo.rs_simple_encode_msg",
    "ريدسولو_رس_فورني_سيندروميس": "reedsolo.rs_forney_syndromes",
    "ريدسولو_رس_كالك_سيندروميس": "reedsolo.rs_calc_syndromes",
    "ريدسولو_رس_كوريكت_مسج": "reedsolo.rs_correct_msg",
    "ريدسولو_رس_كوريكت_مسج_نوفسيند": "reedsolo.rs_correct_msg_nofsynd",
    "ريدسولو_رس_كوريكت_يراتا": "reedsolo.rs_correct_errata",
    "ريدسولو_رس_ينكود_مسج": "reedsolo.rs_encode_msg",
    "ريدسولو_روه_بريميس_1": "reedsolo.rwh_primes1",
    "ريدسولو_ريد_سولومون_خطأ": "reedsolo.ReedSolomonError",
    "ريدسولو_ينيت_تابليس": "reedsolo.init_tables",
}

REEDSOLO_CONSTS = {
}

IMPORT_MODULES = ['reedsolo']
IMPORT_CHECK = r"(?<![\w.])(?:reedsolo)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

REEDSOLO_HELP = [
    "# reedsolo - مكتبة reedsolo للغة APL",
]

_REEDSOLO_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _reedsolo_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in REEDSOLO_CONSTS:
        return REEDSOLO_CONSTS[word]
    if word in REEDSOLO_FUNCS:
        return REEDSOLO_FUNCS[word] + (open_paren or "")
    return match.group(0)


def REEDSOLO_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _REEDSOLO_TOKEN.sub(_reedsolo_replace, text)
