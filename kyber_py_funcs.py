"""مولّد تلقائياً — مكتبة kyber_py لـ APL.

مكتبة kyber_py للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية kyber_py، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

KYBER_PY_FUNCS = {
    "كيبير_بي_بولينوميالس_بولينوميالس_جينيريك_جينيريك_كثير_حدود": "kyber_py.polynomials.polynomials_generic.GenericPolynomial",
    "كيبير_بي_بولينوميالس_بولينوميالس_جينيريك_جينيريك_كثير_حدود_ريدوك_كويفيسينتس": "kyber_py.polynomials.polynomials_generic.GenericPolynomial.reduce_coefficients",
    "كيبير_بي_بولينوميالس_بولينوميالس_جينيريك_جينيريك_كثير_حدود_رينج": "kyber_py.polynomials.polynomials_generic.GenericPolynomialRing",
    "كيبير_بي_بولينوميالس_بولينوميالس_جينيريك_جينيريك_كثير_حدود_رينج_جين": "kyber_py.polynomials.polynomials_generic.GenericPolynomialRing.gen",
    "كيبير_بي_بولينوميالس_بولينوميالس_جينيريك_جينيريك_كثير_حدود_رينج_زيرو": "kyber_py.polynomials.polynomials_generic.GenericPolynomialRing.zero",
    "كيبير_بي_بولينوميالس_بولينوميالس_جينيريك_جينيريك_كثير_حدود_رينج_عشوائي_يليمينت": "kyber_py.polynomials.polynomials_generic.GenericPolynomialRing.random_element",
    "كيبير_بي_بولينوميالس_بولينوميالس_جينيريك_جينيريك_كثير_حدود_هل_زيرو": "kyber_py.polynomials.polynomials_generic.GenericPolynomial.is_zero",
    "كيبير_بي_بولينوميالس_بولينوميالس_جينيريك_جينيريك_كثير_حدود_هل_كونستانت": "kyber_py.polynomials.polynomials_generic.GenericPolynomial.is_constant",
    "كيبير_بي_بولينوميالس_بولينوميالس_كثير_حدود": "kyber_py.polynomials.polynomials.Polynomial",
    "كيبير_بي_بولينوميالس_بولينوميالس_كثير_حدود_NTT": "kyber_py.polynomials.polynomials.PolynomialNTT",
    "كيبير_بي_بولينوميالس_بولينوميالس_كثير_حدود_NTT_إلى_نت": "kyber_py.polynomials.polynomials.PolynomialNTT.to_ntt",
    "كيبير_بي_بولينوميالس_بولينوميالس_كثير_حدود_NTT_فروم_نت": "kyber_py.polynomials.polynomials.PolynomialNTT.from_ntt",
    "كيبير_بي_بولينوميالس_بولينوميالس_كثير_حدود_إلى_نت": "kyber_py.polynomials.polynomials.Polynomial.to_ntt",
    "كيبير_بي_بولينوميالس_بولينوميالس_كثير_حدود_ديكومبريس": "kyber_py.polynomials.polynomials.Polynomial.decompress",
    "كيبير_بي_بولينوميالس_بولينوميالس_كثير_حدود_رينج": "kyber_py.polynomials.polynomials.PolynomialRing",
    "كيبير_بي_بولينوميالس_بولينوميالس_كثير_حدود_رينج_ديكود": "kyber_py.polynomials.polynomials.PolynomialRing.decode",
    "كيبير_بي_بولينوميالس_بولينوميالس_كثير_حدود_رينج_كبد": "kyber_py.polynomials.polynomials.PolynomialRing.cbd",
    "كيبير_بي_بولينوميالس_بولينوميالس_كثير_حدود_رينج_نت_عينة": "kyber_py.polynomials.polynomials.PolynomialRing.ntt_sample",
    "كيبير_بي_بولينوميالس_بولينوميالس_كثير_حدود_فروم_نت": "kyber_py.polynomials.polynomials.Polynomial.from_ntt",
    "كيبير_بي_بولينوميالس_بولينوميالس_كثير_حدود_كومبريس": "kyber_py.polynomials.polynomials.Polynomial.compress",
    "كيبير_بي_بولينوميالس_بولينوميالس_كثير_حدود_ينكود": "kyber_py.polynomials.polynomials.Polynomial.encode",
    "كيبير_بي_كيبير_كيبير_كيبير": "kyber_py.kyber.kyber.Kyber",
    "كيبير_بي_كيبير_كيبير_كيبير_ديكابس": "kyber_py.kyber.kyber.Kyber.decaps",
    "كيبير_بي_كيبير_كيبير_كيبير_ضبط_دربج_سيد": "kyber_py.kyber.kyber.Kyber.set_drbg_seed",
    "كيبير_بي_كيبير_كيبير_كيبير_كيجين": "kyber_py.kyber.kyber.Kyber.keygen",
    "كيبير_بي_كيبير_كيبير_كيبير_ينكابس": "kyber_py.kyber.kyber.Kyber.encaps",
    "كيبير_بي_مل_كيم_بكس_دك_إلى_بيم": "kyber_py.ml_kem.pkcs.dk_to_pem",
    "كيبير_بي_مل_كيم_بكس_دك_إلى_دير": "kyber_py.ml_kem.pkcs.dk_to_der",
    "كيبير_بي_مل_كيم_بكس_دك_فروم_بيم": "kyber_py.ml_kem.pkcs.dk_from_pem",
    "كيبير_بي_مل_كيم_بكس_دك_فروم_دير": "kyber_py.ml_kem.pkcs.dk_from_der",
    "كيبير_بي_مل_كيم_بكس_يك_إلى_بيم": "kyber_py.ml_kem.pkcs.ek_to_pem",
    "كيبير_بي_مل_كيم_بكس_يك_إلى_دير": "kyber_py.ml_kem.pkcs.ek_to_der",
    "كيبير_بي_مل_كيم_بكس_يك_فروم_بيم": "kyber_py.ml_kem.pkcs.ek_from_pem",
    "كيبير_بي_مل_كيم_بكس_يك_فروم_دير": "kyber_py.ml_kem.pkcs.ek_from_der",
    "كيبير_بي_مل_كيم_مل_كيم_ML_KEM": "kyber_py.ml_kem.ml_kem.ML_KEM",
    "كيبير_بي_مل_كيم_مل_كيم_ML_KEM_ديكابس": "kyber_py.ml_kem.ml_kem.ML_KEM.decaps",
    "كيبير_بي_مل_كيم_مل_كيم_ML_KEM_ضبط_دربج_سيد": "kyber_py.ml_kem.ml_kem.ML_KEM.set_drbg_seed",
    "كيبير_بي_مل_كيم_مل_كيم_ML_KEM_كيجين": "kyber_py.ml_kem.ml_kem.ML_KEM.keygen",
    "كيبير_بي_مل_كيم_مل_كيم_ML_KEM_مفتاح_ديريف": "kyber_py.ml_kem.ml_kem.ML_KEM.key_derive",
    "كيبير_بي_مل_كيم_مل_كيم_ML_KEM_ينكابس": "kyber_py.ml_kem.ml_kem.ML_KEM.encaps",
    "كيبير_بي_مودوليس_مودوليس_جينيريك_جينيريك_ماتريكس": "kyber_py.modules.modules_generic.GenericMatrix",
    "كيبير_بي_مودوليس_مودوليس_جينيريك_جينيريك_ماتريكس_بدّل": "kyber_py.modules.modules_generic.GenericMatrix.transpose",
    "كيبير_بي_مودوليس_مودوليس_جينيريك_جينيريك_ماتريكس_بدّل_سيلف": "kyber_py.modules.modules_generic.GenericMatrix.transpose_self",
    "كيبير_بي_مودوليس_مودوليس_جينيريك_جينيريك_ماتريكس_دوت": "kyber_py.modules.modules_generic.GenericMatrix.dot",
    "كيبير_بي_مودوليس_مودوليس_جينيريك_جينيريك_ماتريكس_ديم": "kyber_py.modules.modules_generic.GenericMatrix.dim",
    "كيبير_بي_مودوليس_مودوليس_جينيريك_جينيريك_ماتريكس_ريدوك_كويفيسينتس": "kyber_py.modules.modules_generic.GenericMatrix.reduce_coefficients",
    "كيبير_بي_مودوليس_مودوليس_جينيريك_جينيريك_مودول": "kyber_py.modules.modules_generic.GenericModule",
    "كيبير_بي_مودوليس_مودوليس_جينيريك_جينيريك_مودول_عشوائي_يليمينت": "kyber_py.modules.modules_generic.GenericModule.random_element",
    "كيبير_بي_مودوليس_مودوليس_جينيريك_جينيريك_مودول_فيكتور": "kyber_py.modules.modules_generic.GenericModule.vector",
    "كيبير_بي_مودوليس_مودوليس_فيكتور": "kyber_py.modules.modules.Vector",
    "كيبير_بي_مودوليس_مودوليس_ماتريكس": "kyber_py.modules.modules.Matrix",
    "كيبير_بي_مودوليس_مودوليس_ماتريكس_إلى_نت": "kyber_py.modules.modules.Matrix.to_ntt",
    "كيبير_بي_مودوليس_مودوليس_ماتريكس_ديكومبريس": "kyber_py.modules.modules.Matrix.decompress",
    "كيبير_بي_مودوليس_مودوليس_ماتريكس_فروم_نت": "kyber_py.modules.modules.Matrix.from_ntt",
    "كيبير_بي_مودوليس_مودوليس_ماتريكس_كومبريس": "kyber_py.modules.modules.Matrix.compress",
    "كيبير_بي_مودوليس_مودوليس_ماتريكس_ينكود": "kyber_py.modules.modules.Matrix.encode",
    "كيبير_بي_مودوليس_مودوليس_مودول": "kyber_py.modules.modules.Module",
    "كيبير_بي_مودوليس_مودوليس_مودول_ديكود_فيكتور": "kyber_py.modules.modules.Module.decode_vector",
    "كيبير_بي_مودوليس_مودوليس_مودول_فيكتور": "kyber_py.modules.modules.Module.vector",
    "كيبير_بي_وتيليتيس_وتيلس_بيت_عدد": "kyber_py.utilities.utils.bit_count",
    "كيبير_بي_وتيليتيس_وتيلس_سيليكت_بايتات": "kyber_py.utilities.utils.select_bytes",
    "كيبير_بي_وتيليتيس_وتيلس_كسور_بايتات": "kyber_py.utilities.utils.xor_bytes",
}

KYBER_PY_CONSTS = {
}

IMPORT_MODULES = ['kyber_py', 'kyber_py.kyber.kyber', 'kyber_py.ml_kem.ml_kem', 'kyber_py.ml_kem.pkcs', 'kyber_py.modules.modules', 'kyber_py.modules.modules_generic', 'kyber_py.polynomials.polynomials', 'kyber_py.polynomials.polynomials_generic', 'kyber_py.utilities.utils']
IMPORT_CHECK = r"(?<![\w.])(?:kyber_py)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

KYBER_PY_HELP = [
    "# kyber_py - مكتبة kyber_py للغة APL",
]

_KYBER_PY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _kyber_py_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in KYBER_PY_CONSTS:
        return KYBER_PY_CONSTS[word]
    if word in KYBER_PY_FUNCS:
        return KYBER_PY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def KYBER_PY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _KYBER_PY_TOKEN.sub(_kyber_py_replace, text)
