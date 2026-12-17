"""مولّد تلقائياً — مكتبة pindakaas لـ APL.

مكتبة pindakaas للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pindakaas، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PINDAKAAS_FUNCS = {
    "بينداكاس_سولفير_ستاتوس": "pindakaas.solver.Status",
    "بينداكاس_سولفير_سولفير": "pindakaas.solver.Solver",
    "بينداكاس_سولفير_سولفير_سولف": "pindakaas.solver.Solver.solve",
    "بينداكاس_سولفير_كا_دي_كا_L": "pindakaas.solver.CaDiCaL",
    "بينداكاس_سولفير_كا_دي_كا_L_أضف_كلاوس": "pindakaas.solver.CaDiCaL.add_clause",
    "بينداكاس_سولفير_كا_دي_كا_L_أضف_ينكودينج": "pindakaas.solver.CaDiCaL.add_encoding",
    "بينداكاس_سولفير_كا_دي_كا_L_جديد_فار_مدى": "pindakaas.solver.CaDiCaL.new_var_range",
    "بينداكاس_سولفير_كيسات": "pindakaas.solver.Kissat",
    "بينداكاس_سولفير_كيسات_أضف_كلاوس": "pindakaas.solver.Kissat.add_clause",
    "بينداكاس_سولفير_كيسات_أضف_ينكودينج": "pindakaas.solver.Kissat.add_encoding",
    "بينداكاس_سولفير_كيسات_جديد_فار_مدى": "pindakaas.solver.Kissat.new_var_range",
    "بينداكاس_سولفير_ميني_سات": "pindakaas.solver.MiniSat",
    "بينداكاس_سولفير_ميني_سات_أضف_كلاوس": "pindakaas.solver.MiniSat.add_clause",
    "بينداكاس_سولفير_ميني_سات_أضف_ينكودينج": "pindakaas.solver.MiniSat.add_encoding",
    "بينداكاس_سولفير_ميني_سات_جديد_فار_مدى": "pindakaas.solver.MiniSat.new_var_range",
    "بينداكاس_سولفير_نتيجة": "pindakaas.solver.Result",
    "بينداكاس_سولفير_نتيجة_فيليد": "pindakaas.solver.Result.failed",
    "بينداكاس_سولفير_نتيجة_قيمة": "pindakaas.solver.Result.value",
    "بينداكاس_صحيح_فار": "pindakaas.IntVar",
    "بينداكاس_صحيح_فار_أدنى": "pindakaas.IntVar.min",
    "بينداكاس_صحيح_فار_أقصى": "pindakaas.IntVar.max",
    "بينداكاس_صحيح_فار_عند_ليست": "pindakaas.IntVar.at_least",
    "بينداكاس_صحيح_فار_عند_موست": "pindakaas.IntVar.at_most",
    "بينداكاس_صحيح_فار_قيمة": "pindakaas.IntVar.value",
    "بينداكاس_صحيح_فار_كارد": "pindakaas.IntVar.card",
    "بينداكاس_صحيح_فار_كونسترين": "pindakaas.IntVar.constrain",
    "بينداكاس_صحيح_فار_يكوالس": "pindakaas.IntVar.equals",
    "بينداكاس_فورمولا": "pindakaas.Formula",
    "بينداكاس_فورمولا_يمبليد_حسب": "pindakaas.Formula.implied_by",
    "بينداكاس_ليت": "pindakaas.Lit",
    "بينداكاس_ليت_فار": "pindakaas.Lit.var",
    "بينداكاس_ليت_فروم_راو": "pindakaas.Lit.from_raw",
    "بينداكاس_ليت_هل_نيجاتيد": "pindakaas.Lit.is_negated",
    "بينداكاس_ونساتيسفيابل": "pindakaas.Unsatisfiable",
    "بينداكاس_ينفاليد_ينكودير": "pindakaas.InvalidEncoder",
    "بينداكاس_ينكودير": "pindakaas.Encoder",
    "بينداكاس_ينكودينج_CNF": "pindakaas.encoding.CNF",
    "بينداكاس_ينكودينج_CNF_أضف_كلاوس": "pindakaas.encoding.CNF.add_clause",
    "بينداكاس_ينكودينج_CNF_أضف_ينكودينج": "pindakaas.encoding.CNF.add_encoding",
    "بينداكاس_ينكودينج_CNF_إلى_ديماكس": "pindakaas.encoding.CNF.to_dimacs",
    "بينداكاس_ينكودينج_CNF_جديد_فار_مدى": "pindakaas.encoding.CNF.new_var_range",
    "بينداكاس_ينكودينج_CNF_فاريابليس": "pindakaas.encoding.CNF.variables",
    "بينداكاس_ينكودينج_CNF_كلاوسيس": "pindakaas.encoding.CNF.clauses",
    "بينداكاس_ينكودينج_WCNF": "pindakaas.encoding.WCNF",
    "بينداكاس_ينكودينج_WCNF_أضف_ويغتيد_كلاوس": "pindakaas.encoding.WCNF.add_weighted_clause",
    "بينداكاس_ينكودينج_WCNF_ويغتيد_كلاوسيس": "pindakaas.encoding.WCNF.weighted_clauses",
    "بينداكاس_ينكودينج_كلاوس_داتاباس": "pindakaas.encoding.ClauseDatabase",
    "بينداكاس_ينكودينج_كلاوس_داتاباس_أضف_كلاوس": "pindakaas.encoding.ClauseDatabase.add_clause",
    "بينداكاس_ينكودينج_كلاوس_داتاباس_أضف_ينكودينج": "pindakaas.encoding.ClauseDatabase.add_encoding",
    "بينداكاس_ينكودينج_كلاوس_داتاباس_جديد_صحيح_فار": "pindakaas.encoding.ClauseDatabase.new_int_var",
    "بينداكاس_ينكودينج_كلاوس_داتاباس_جديد_فار": "pindakaas.encoding.ClauseDatabase.new_var",
    "بينداكاس_ينكودينج_كلاوس_داتاباس_جديد_فار_مدى": "pindakaas.encoding.ClauseDatabase.new_var_range",
    "بينداكاس_ينكودينج_كلاوس_داتاباس_جديد_فارس": "pindakaas.encoding.ClauseDatabase.new_vars",
    "بينداكاس_ينكودينج_كلاوس_داتاباس_صحيح_فار_فروم_بيناري_ليتيرالس": "pindakaas.encoding.ClauseDatabase.int_var_from_binary_literals",
    "بينداكاس_ينكودينج_كلاوس_داتاباس_صحيح_فار_فروم_ديريكت_ليتيرالس": "pindakaas.encoding.ClauseDatabase.int_var_from_direct_literals",
    "بينداكاس_ينكودينج_كلاوس_داتاباس_صحيح_فار_فروم_وردير_ليتيرالس": "pindakaas.encoding.ClauseDatabase.int_var_from_order_literals",
}

PINDAKAAS_CONSTS = {
}

IMPORT_MODULES = ['pindakaas', 'pindakaas.encoding', 'pindakaas.solver']
IMPORT_CHECK = r"(?<![\w.])(?:pindakaas)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PINDAKAAS_HELP = [
    "# pindakaas - مكتبة pindakaas للغة APL",
]

_PINDAKAAS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pindakaas_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PINDAKAAS_CONSTS:
        return PINDAKAAS_CONSTS[word]
    if word in PINDAKAAS_FUNCS:
        return PINDAKAAS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PINDAKAAS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PINDAKAAS_TOKEN.sub(_pindakaas_replace, text)
