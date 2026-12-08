"""مولّد تلقائياً — مكتبة bosskamagic لـ APL.

مكتبة bosskamagic للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية bosskamagic، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BOSSKAMAGIC_FUNCS = {
    "بوسكاماجيك_تسب_جينيتيك_سيتي": "bosskamagic.tsp_genetic.City",
    "بوسكاماجيك_تسب_جينيتيك_سيتي_ديستانك_إلى": "bosskamagic.tsp_genetic.City.distance_to",
    "بوسكاماجيك_تسب_جينيتيك_سيمبل_TSPGA": "bosskamagic.tsp_genetic.SimpleTSPGA",
    "بوسكاماجيك_تسب_جينيتيك_سيمبل_TSPGA_إنشاء_بوبولاتيون": "bosskamagic.tsp_genetic.SimpleTSPGA.create_population",
    "بوسكاماجيك_تسب_جينيتيك_سيمبل_TSPGA_إنشاء_ينديفيدوال": "bosskamagic.tsp_genetic.SimpleTSPGA.create_individual",
    "بوسكاماجيك_تسب_جينيتيك_سيمبل_TSPGA_برينت_تاور": "bosskamagic.tsp_genetic.SimpleTSPGA.print_tour",
    "بوسكاماجيك_تسب_جينيتيك_سيمبل_TSPGA_سولف": "bosskamagic.tsp_genetic.SimpleTSPGA.solve",
    "بوسكاماجيك_تسب_جينيتيك_سيمبل_TSPGA_سيليكت_بارينت": "bosskamagic.tsp_genetic.SimpleTSPGA.select_parent",
    "بوسكاماجيك_تسب_جينيتيك_سيمبل_TSPGA_كالكولات_ديستانك": "bosskamagic.tsp_genetic.SimpleTSPGA.calculate_distance",
    "بوسكاماجيك_تسب_جينيتيك_سيمبل_TSPGA_كالكولات_فيتنيس": "bosskamagic.tsp_genetic.SimpleTSPGA.calculate_fitness",
    "بوسكاماجيك_تسب_جينيتيك_سيمبل_TSPGA_كروسوفير": "bosskamagic.tsp_genetic.SimpleTSPGA.crossover",
    "بوسكاماجيك_تسب_جينيتيك_سيمبل_TSPGA_موتات": "bosskamagic.tsp_genetic.SimpleTSPGA.mutate",
    "بوسكاماجيك_لوجيك_اند_بيس_بروبوسيتيونال_لوجيك": "bosskamagic.logic_and_bayes.PropositionalLogic",
    "بوسكاماجيك_لوجيك_اند_بيس_بروبوسيتيونال_لوجيك_بارس_فورمولا": "bosskamagic.logic_and_bayes.PropositionalLogic.parse_formula",
    "بوسكاماجيك_لوجيك_اند_بيس_بروبوسيتيونال_لوجيك_برينت_تروث_تابل": "bosskamagic.logic_and_bayes.PropositionalLogic.print_truth_table",
    "بوسكاماجيك_لوجيك_اند_بيس_بروبوسيتيونال_لوجيك_جينيرات_تروث_تابل": "bosskamagic.logic_and_bayes.PropositionalLogic.generate_truth_table",
    "بوسكاماجيك_لوجيك_اند_بيس_بروبوسيتيونال_لوجيك_دبل_ساتيسفيابل": "bosskamagic.logic_and_bayes.PropositionalLogic.dpll_satisfiable",
    "بوسكاماجيك_لوجيك_اند_بيس_بروبوسيتيونال_لوجيك_هل_ساتيسفيابل": "bosskamagic.logic_and_bayes.PropositionalLogic.is_satisfiable",
    "بوسكاماجيك_لوجيك_اند_بيس_بروبوسيتيونال_لوجيك_يفالوات_فورمولا": "bosskamagic.logic_and_bayes.PropositionalLogic.evaluate_formula",
    "بوسكاماجيك_لوجيك_اند_بيس_بروبوسيتيونال_لوجيك_يفالوات_كلاوس": "bosskamagic.logic_and_bayes.PropositionalLogic.evaluate_clause",
    "بوسكاماجيك_لوجيك_اند_بيس_بيس_ثيوريم": "bosskamagic.logic_and_bayes.BayesTheorem",
    "بوسكاماجيك_لوجيك_اند_بيس_بيس_ثيوريم_كالكولات_بوستيريور": "bosskamagic.logic_and_bayes.BayesTheorem.calculate_posterior",
    "بوسكاماجيك_لوجيك_اند_بيس_بيس_ثيوريم_كالكولات_مارجينال": "bosskamagic.logic_and_bayes.BayesTheorem.calculate_marginal",
    "بوسكاماجيك_لوجيك_اند_بيس_بيس_ثيوريم_ميديكال_دياجنوسيس_يكسامبل": "bosskamagic.logic_and_bayes.BayesTheorem.medical_diagnosis_example",
    "بوسكاماجيك_لوجيك_اند_بيس_لوجيكال_وبيراتورس": "bosskamagic.logic_and_bayes.LogicalOperators",
    "بوسكاماجيك_لوجيك_اند_بيس_لوجيكال_وبيراتورس_AND": "bosskamagic.logic_and_bayes.LogicalOperators.AND",
    "بوسكاماجيك_لوجيك_اند_بيس_لوجيكال_وبيراتورس_NOT": "bosskamagic.logic_and_bayes.LogicalOperators.NOT",
    "بوسكاماجيك_لوجيك_اند_بيس_لوجيكال_وبيراتورس_OR": "bosskamagic.logic_and_bayes.LogicalOperators.OR",
    "بوسكاماجيك_لوجيك_اند_بيس_لوجيكال_وبيراتورس_برينت_تروث_تابل_باسيك": "bosskamagic.logic_and_bayes.LogicalOperators.print_truth_table_basic",
    "بوسكاماجيك_لوجيك_اند_بيس_لوجيكال_وبيراتورس_بيكونديتيونال": "bosskamagic.logic_and_bayes.LogicalOperators.BICONDITIONAL",
    "بوسكاماجيك_لوجيك_اند_بيس_لوجيكال_وبيراتورس_يمبليس": "bosskamagic.logic_and_bayes.LogicalOperators.IMPLIES",
    "بوسكاماجيك_لوجيك_اند_بيس_نيف_بيس_كلاسيفير": "bosskamagic.logic_and_bayes.NaiveBayesClassifier",
    "بوسكاماجيك_لوجيك_اند_بيس_نيف_بيس_كلاسيفير_بريديكت": "bosskamagic.logic_and_bayes.NaiveBayesClassifier.predict",
    "بوسكاماجيك_لوجيك_اند_بيس_نيف_بيس_كلاسيفير_بريديكت_بروبا": "bosskamagic.logic_and_bayes.NaiveBayesClassifier.predict_proba",
    "بوسكاماجيك_لوجيك_اند_بيس_نيف_بيس_كلاسيفير_ترين": "bosskamagic.logic_and_bayes.NaiveBayesClassifier.train",
    "بوسكاماجيك_يغت_كوينس_جينيتيك_سيمبل_كوينس_GA": "bosskamagic.eight_queens_genetic.SimpleQueensGA",
    "بوسكاماجيك_يغت_كوينس_جينيتيك_سيمبل_كوينس_GA_إنشاء_بوبولاتيون": "bosskamagic.eight_queens_genetic.SimpleQueensGA.create_population",
    "بوسكاماجيك_يغت_كوينس_جينيتيك_سيمبل_كوينس_GA_إنشاء_ينديفيدوال": "bosskamagic.eight_queens_genetic.SimpleQueensGA.create_individual",
    "بوسكاماجيك_يغت_كوينس_جينيتيك_سيمبل_كوينس_GA_برينت_بورد": "bosskamagic.eight_queens_genetic.SimpleQueensGA.print_board",
    "بوسكاماجيك_يغت_كوينس_جينيتيك_سيمبل_كوينس_GA_سولف": "bosskamagic.eight_queens_genetic.SimpleQueensGA.solve",
    "بوسكاماجيك_يغت_كوينس_جينيتيك_سيمبل_كوينس_GA_سيليكت_بارينت": "bosskamagic.eight_queens_genetic.SimpleQueensGA.select_parent",
    "بوسكاماجيك_يغت_كوينس_جينيتيك_سيمبل_كوينس_GA_كالكولات_فيتنيس": "bosskamagic.eight_queens_genetic.SimpleQueensGA.calculate_fitness",
    "بوسكاماجيك_يغت_كوينس_جينيتيك_سيمبل_كوينس_GA_كروسوفير": "bosskamagic.eight_queens_genetic.SimpleQueensGA.crossover",
    "بوسكاماجيك_يغت_كوينس_جينيتيك_سيمبل_كوينس_GA_موتات": "bosskamagic.eight_queens_genetic.SimpleQueensGA.mutate",
}

BOSSKAMAGIC_CONSTS = {
}

IMPORT_MODULES = ['bosskamagic', 'bosskamagic.eight_queens_genetic', 'bosskamagic.logic_and_bayes', 'bosskamagic.tsp_genetic']
IMPORT_CHECK = r"(?<![\w.])(?:bosskamagic)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BOSSKAMAGIC_HELP = [
    "# bosskamagic - مكتبة bosskamagic للغة APL",
]

_BOSSKAMAGIC_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _bosskamagic_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BOSSKAMAGIC_CONSTS:
        return BOSSKAMAGIC_CONSTS[word]
    if word in BOSSKAMAGIC_FUNCS:
        return BOSSKAMAGIC_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BOSSKAMAGIC_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BOSSKAMAGIC_TOKEN.sub(_bosskamagic_replace, text)
