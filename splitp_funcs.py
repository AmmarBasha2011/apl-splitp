"""مولّد تلقائياً — مكتبة splitp لـ APL.

مكتبة splitp للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية splitp، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SPLITP_FUNCS = {
    "سبليتب_اليجنمينت_اليجنمينت": "splitp.alignment.Alignment",
    "سبليتب_اليجنمينت_اليجنمينت_سوب_اليجنمينت": "splitp.alignment.Alignment.sub_alignment",
    "سبليتب_بارسيرس_فاستا_اقرأ_اليجنمينت_فروم_ملف": "splitp.parsers.fasta.read_alignment_from_file",
    "سبليتب_بارسيرس_فاستا_باتيرن_بروبس_فروم_اليجنمينت": "splitp.parsers.fasta.pattern_probs_from_alignment",
    "سبليتب_بارسيرس_فاستا_باتيرن_كاونتس_إلى_بروبس": "splitp.parsers.fasta.pattern_counts_to_probs",
    "سبليتب_بارسيرس_فاستا_جلب_باتيرن_كاونتس": "splitp.parsers.fasta.get_pattern_counts",
    "سبليتب_بارسيرس_فاستا_فاستا_إلى_قاموس": "splitp.parsers.fasta.fasta_to_dict",
    "سبليتب_بارسيرس_نيويك_جسون_إلى_نيويك": "splitp.parsers.newick.json_to_newick",
    "سبليتب_بارسيرس_نيويك_ستريب_نيويك": "splitp.parsers.newick.strip_newick",
    "سبليتب_بارسيرس_نيويك_موف_تري_يدج_لابيلس_إلى_نوديس": "splitp.parsers.newick.move_tree_edge_labels_to_nodes",
    "سبليتب_بارسيرس_نيويك_نيويك_إلى_جسون": "splitp.parsers.newick.newick_to_json",
    "سبليتب_تريس_بالانسيد_نيويك_تري": "splitp.trees.balanced_newick_tree",
    "سبليتب_سبليتس_فورمات_قسّم": "splitp.splits.format_split",
    "سبليتب_سبليتس_قسّم_بالانك": "splitp.splits.split_balance",
    "سبليتب_سبليتس_كل_سبليتس": "splitp.splits.all_splits",
    "سبليتب_سكوانجليس_سكوانجل_يفالواتور": "splitp.squangles.SquangleEvaluator",
    "سبليتب_سكوانجليس_سكوانجل_يفالواتور_إلى_باتيرن": "splitp.squangles.SquangleEvaluator.to_pattern",
    "سبليتب_سكوانجليس_سكوانجل_يفالواتور_إلى_صحيح": "splitp.squangles.SquangleEvaluator.to_int",
    "سبليتب_سكوانجليس_سكوانجل_يفالواتور_اقرأ_كثير_حدود": "splitp.squangles.SquangleEvaluator.read_polynomial",
    "سبليتب_سكوانجليس_سكوانجل_يفالواتور_ترانسفورميد_بروب_ديست": "splitp.squangles.SquangleEvaluator.transformed_prob_dist",
    "سبليتب_سكوانجليس_سكوانجل_يفالواتور_جلب_بولينوميالس": "splitp.squangles.SquangleEvaluator.get_polynomials",
    "سبليتب_سكوانجليس_سكوانجل_يفالواتور_يفالوات_كثير_حدود": "splitp.squangles.SquangleEvaluator.evaluate_polynomial",
    "سبليتب_سيمولاتيون_جلب_باتيرن_بروبابيليتيس": "splitp.simulation.get_pattern_probabilities",
    "سبليتب_سيمولاتيون_جينيرات_اليجنمينت": "splitp.simulation.generate_alignment",
    "سبليتب_سيمولاتيون_دراو_فروم_مولتينوميال": "splitp.simulation.draw_from_multinomial",
    "سبليتب_سيمولاتيون_يفولف_باتيرن": "splitp.simulation.evolve_pattern",
    "سبليتب_فيلوجيني_فيلوجيني": "splitp.phylogeny.Phylogeny",
    "سبليتب_فيلوجيني_فيلوجيني_جلب_بارينت": "splitp.phylogeny.Phylogeny.get_parent",
    "سبليتب_فيلوجيني_فيلوجيني_جلب_تاكسا": "splitp.phylogeny.Phylogeny.get_taxa",
    "سبليتب_فيلوجيني_فيلوجيني_جلب_ديسيندانتس": "splitp.phylogeny.Phylogeny.get_descendants",
    "سبليتب_فيلوجيني_فيلوجيني_جلب_نوم_تاكسا": "splitp.phylogeny.Phylogeny.get_num_taxa",
    "سبليتب_فيلوجيني_فيلوجيني_جلب_نوم_نوديس": "splitp.phylogeny.Phylogeny.get_num_nodes",
    "سبليتب_فيلوجيني_فيلوجيني_دراو": "splitp.phylogeny.Phylogeny.draw",
    "سبليتب_فيلوجيني_فيلوجيني_روت": "splitp.phylogeny.Phylogeny.root",
    "سبليتب_فيلوجيني_فيلوجيني_سبليتس": "splitp.phylogeny.Phylogeny.splits",
    "سبليتب_فيلوجيني_فيلوجيني_فورمات_قسّم": "splitp.phylogeny.Phylogeny.format_split",
    "سبليتب_فيلوجيني_فيلوجيني_نود_فهرس": "splitp.phylogeny.Phylogeny.node_index",
    "سبليتب_فيلوجيني_فيلوجيني_نوديس": "splitp.phylogeny.Phylogeny.nodes",
    "سبليتب_فيلوجيني_فيلوجيني_هل_روت": "splitp.phylogeny.Phylogeny.is_root",
    "سبليتب_فيلوجيني_فيلوجيني_هل_ليف": "splitp.phylogeny.Phylogeny.is_leaf",
    "سبليتب_فيلوجيني_فيلوجيني_ونروتيد_نيتوركس_جراف": "splitp.phylogeny.Phylogeny.unrooted_networkx_graph",
    "سبليتب_فيلوجينيتيكس_JC_كوريكتيد_ديستانك_ماتريكس": "splitp.phylogenetics.JC_corrected_distance_matrix",
    "سبليتب_فيلوجينيتيكس_اربط_نوديس": "splitp.phylogenetics.join_nodes",
    "سبليتب_فيلوجينيتيكس_بارسيموني_سكور": "splitp.phylogenetics.parsimony_score",
    "سبليتب_فيلوجينيتيكس_تري_فروم_سبليتس": "splitp.phylogenetics.tree_from_splits",
    "سبليتب_فيلوجينيتيكس_ديستانك_ماتريكس": "splitp.phylogenetics.distance_matrix",
    "سبليتب_فيلوجينيتيكس_ستار_تري": "splitp.phylogenetics.star_tree",
    "سبليتب_فيلوجينيتيكس_فلاتينينج_رانك_1_ابروكسيماتيون": "splitp.phylogenetics.flattening_rank_1_approximation",
    "سبليتب_فيلوجينيتيكس_فلاتينينج_رانك_1_ابروكسيماتيون_ديفيرجينك": "splitp.phylogenetics.flattening_rank_1_approximation_divergence",
    "سبليتب_فيلوجينيتيكس_فلاتينينج_رانك_ك_ابروكسيماتيون": "splitp.phylogenetics.flattening_rank_k_approximation",
    "سبليتب_فيلوجينيتيكس_قسّم_تري_بارسيموني": "splitp.phylogenetics.split_tree_parsimony",
    "سبليتب_فيلوجينيتيكس_قسّم_سكور": "splitp.phylogenetics.split_score",
    "سبليتب_فيلوجينيتيكس_ميدبوينت_روتينج": "splitp.phylogenetics.midpoint_rooting",
    "سبليتب_فيلوجينيتيكس_نيغباور_جوينينج": "splitp.phylogenetics.neighbour_joining",
    "سبليتب_فيلوجينيتيكس_نيويك_نص_فروم_سبليتس": "splitp.phylogenetics.newick_string_from_splits",
    "سبليتب_فيلوجينيتيكس_هارتيجان_الجوريثم": "splitp.phylogenetics.hartigan_algorithm",
    "سبليتب_فيلوجينيتيكس_يريكسون_SVD": "splitp.phylogenetics.erickson_SVD",
    "سبليتب_فيلوجينيتيكس_يوكليدين_قسّم_ديستانك": "splitp.phylogenetics.euclidean_split_distance",
    "سبليتب_كونستروكتيونس_سوبفلاتينينج": "splitp.constructions.subflattening",
    "سبليتب_كونستروكتيونس_فلاتينينج": "splitp.constructions.flattening",
    "سبليتب_ماتريكس_فروبينيوس_نورم": "splitp.matrix.frobenius_norm",
    "سبليتب_ماتريكس_هل_سبارس": "splitp.matrix.is_sparse",
    "سبليتب_موديل_GTR": "splitp.model.GTR",
    "سبليتب_موديل_GTR_جوكيس_كانتور": "splitp.model.GTR.JukesCantor",
    "سبليتب_موديل_GTR_كيمورا": "splitp.model.GTR.Kimura",
    "سبليتب_موديل_موديل": "splitp.model.model",
    "سبليتب_موديل_موديل_ترانسيتيون_ماتريكس": "splitp.model.model.transition_matrix",
    "سبليتب_ينومس_دراو_فورمات": "splitp.enums.DrawFormat",
    "سبليتب_ينومس_فلات_فورمات": "splitp.enums.FlatFormat",
    "سبليتب_ينومس_موديل": "splitp.enums.Model",
    "سبليتب_ينومس_ميثود": "splitp.enums.Method",
}

SPLITP_CONSTS = {
}

IMPORT_MODULES = ['splitp', 'splitp.alignment', 'splitp.constructions', 'splitp.enums', 'splitp.matrix', 'splitp.model', 'splitp.parsers.fasta', 'splitp.parsers.newick', 'splitp.phylogenetics', 'splitp.phylogeny', 'splitp.simulation', 'splitp.splits', 'splitp.squangles', 'splitp.trees']
IMPORT_CHECK = r"(?<![\w.])(?:splitp)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SPLITP_HELP = [
    "# splitp - مكتبة splitp للغة APL",
]

_SPLITP_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _splitp_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SPLITP_CONSTS:
        return SPLITP_CONSTS[word]
    if word in SPLITP_FUNCS:
        return SPLITP_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SPLITP_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SPLITP_TOKEN.sub(_splitp_replace, text)
