"""مولّد تلقائياً — مكتبة dwave_samplers لـ APL.

مكتبة dwave للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية dwave، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DWAVE_SAMPLERS_FUNCS = {
    "دواف_سامبليرس_تابو_تابو_سيرتش_تابو_سيرتش": "dwave.samplers.tabu.tabu_search.TabuSearch",
    "دواف_سامبليرس_تابو_تابو_سيرتش_تابو_سيرتش_بيست_سولوتيون": "dwave.samplers.tabu.tabu_search.TabuSearch.bestSolution",
    "دواف_سامبليرس_تابو_تابو_سيرتش_تابو_سيرتش_بيست_ينيرجي": "dwave.samplers.tabu.tabu_search.TabuSearch.bestEnergy",
    "دواف_سامبليرس_تابو_تابو_سيرتش_تابو_سيرتش_نوم_ريستارتس": "dwave.samplers.tabu.tabu_search.TabuSearch.numRestarts",
    "دواف_سامبليرس_تابو_سامبلير_تابو_سامبلير": "dwave.samplers.tabu.sampler.TabuSampler",
    "دواف_سامبليرس_تابو_سامبلير_تابو_سامبلير_عينة": "dwave.samplers.tabu.sampler.TabuSampler.sample",
    "دواف_سامبليرس_تابو_وتيلس_تيكتوك": "dwave.samplers.tabu.utils.tictoc",
    "دواف_سامبليرس_تري_سامبليرس_تري_ديكومبوسيتيون_سامبلير": "dwave.samplers.tree.samplers.TreeDecompositionSampler",
    "دواف_سامبليرس_تري_سامبليرس_تري_ديكومبوسيتيون_سامبلير_عينة": "dwave.samplers.tree.samplers.TreeDecompositionSampler.sample",
    "دواف_سامبليرس_تري_سامبليرس_تري_ديكومبوسيتيون_سولفير": "dwave.samplers.tree.samplers.TreeDecompositionSolver",
    "دواف_سامبليرس_تري_سامبليرس_تري_ديكومبوسيتيون_سولفير_عينة": "dwave.samplers.tree.samplers.TreeDecompositionSolver.sample",
    "دواف_سامبليرس_جريدي_سامبلير_ستيبيست_ديسينت_سولفير": "dwave.samplers.greedy.sampler.SteepestDescentSolver",
    "دواف_سامبليرس_جريدي_سامبلير_ستيبيست_ديسينت_سولفير_عينة": "dwave.samplers.greedy.sampler.SteepestDescentSolver.sample",
    "دواف_سامبليرس_جريدي_كومبوسيت_ستيبيست_ديسينت_كومبوسيت": "dwave.samplers.greedy.composite.SteepestDescentComposite",
    "دواف_سامبليرس_جريدي_كومبوسيت_ستيبيست_ديسينت_كومبوسيت_عينة": "dwave.samplers.greedy.composite.SteepestDescentComposite.sample",
    "دواف_سامبليرس_سا_سامبلير_افتراضي_بيتا_مدى": "dwave.samplers.sa.sampler.default_beta_range",
    "دواف_سامبليرس_سا_سامبلير_سيمولاتيد_انيلينج_سامبلير": "dwave.samplers.sa.sampler.SimulatedAnnealingSampler",
    "دواف_سامبليرس_سا_سامبلير_سيمولاتيد_انيلينج_سامبلير_عينة": "dwave.samplers.sa.sampler.SimulatedAnnealingSampler.sample",
    "دواف_سامبليرس_سقا_سامبلير_روتور_موديل_انيلينج_سامبلير": "dwave.samplers.sqa.sampler.RotorModelAnnealingSampler",
    "دواف_سامبليرس_سقا_سامبلير_روتور_موديل_انيلينج_سامبلير_عينة": "dwave.samplers.sqa.sampler.RotorModelAnnealingSampler.sample",
    "دواف_سامبليرس_سقا_سامبلير_مسار_ينتيجرال_انيلينج_سامبلير": "dwave.samplers.sqa.sampler.PathIntegralAnnealingSampler",
    "دواف_سامبليرس_سقا_سامبلير_مسار_ينتيجرال_انيلينج_سامبلير_عينة": "dwave.samplers.sqa.sampler.PathIntegralAnnealingSampler.sample",
    "دواف_سامبليرس_عشوائي_سامبلير_عشوائي_سامبلير": "dwave.samplers.random.sampler.RandomSampler",
    "دواف_سامبليرس_عشوائي_سامبلير_عشوائي_سامبلير_عينة": "dwave.samplers.random.sampler.RandomSampler.sample",
}

DWAVE_SAMPLERS_CONSTS = {
}

IMPORT_MODULES = ['dwave', 'dwave.samplers.greedy.composite', 'dwave.samplers.greedy.sampler', 'dwave.samplers.planar.planar', 'dwave.samplers.planar.sampler', 'dwave.samplers.planar.util', 'dwave.samplers.random.sampler', 'dwave.samplers.sa.sampler', 'dwave.samplers.sqa.sampler', 'dwave.samplers.tabu.sampler', 'dwave.samplers.tabu.tabu_search', 'dwave.samplers.tabu.utils', 'dwave.samplers.tree.samplers']
IMPORT_CHECK = r"(?<![\w.])(?:dwave)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DWAVE_SAMPLERS_HELP = [
    "# dwave_samplers - مكتبة dwave للغة APL",
]

_DWAVE_SAMPLERS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _dwave_samplers_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DWAVE_SAMPLERS_CONSTS:
        return DWAVE_SAMPLERS_CONSTS[word]
    if word in DWAVE_SAMPLERS_FUNCS:
        return DWAVE_SAMPLERS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DWAVE_SAMPLERS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DWAVE_SAMPLERS_TOKEN.sub(_dwave_samplers_replace, text)
