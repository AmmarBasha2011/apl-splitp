Last updated: 2026-12-08

# مكتبة splitp للغة APL

مكتبة splitp للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `splitp`.

## التثبيت

```
عمار مكتبة تحميل splitp
```

أو من داخل مشروعك:

```apl
استورد splitp
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `splitp`، فلازم تكون متسطبة:

```
pip install splitp
```

## الكلمات اللي بتضيفها

**71 عنصراً عربياً** (الدوال: 71، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سبليتب_اليجنمينت_اليجنمينت` | `splitp.alignment.Alignment` | دالة |
| `سبليتب_اليجنمينت_اليجنمينت_سوب_اليجنمينت` | `splitp.alignment.Alignment.sub_alignment` | دالة |
| `سبليتب_بارسيرس_فاستا_اقرأ_اليجنمينت_فروم_ملف` | `splitp.parsers.fasta.read_alignment_from_file` | دالة |
| `سبليتب_بارسيرس_فاستا_باتيرن_بروبس_فروم_اليجنمينت` | `splitp.parsers.fasta.pattern_probs_from_alignment` | دالة |
| `سبليتب_بارسيرس_فاستا_باتيرن_كاونتس_إلى_بروبس` | `splitp.parsers.fasta.pattern_counts_to_probs` | دالة |
| `سبليتب_بارسيرس_فاستا_جلب_باتيرن_كاونتس` | `splitp.parsers.fasta.get_pattern_counts` | دالة |
| `سبليتب_بارسيرس_فاستا_فاستا_إلى_قاموس` | `splitp.parsers.fasta.fasta_to_dict` | دالة |
| `سبليتب_بارسيرس_نيويك_جسون_إلى_نيويك` | `splitp.parsers.newick.json_to_newick` | دالة |
| `سبليتب_بارسيرس_نيويك_ستريب_نيويك` | `splitp.parsers.newick.strip_newick` | دالة |
| `سبليتب_بارسيرس_نيويك_موف_تري_يدج_لابيلس_إلى_نوديس` | `splitp.parsers.newick.move_tree_edge_labels_to_nodes` | دالة |
| `سبليتب_بارسيرس_نيويك_نيويك_إلى_جسون` | `splitp.parsers.newick.newick_to_json` | دالة |
| `سبليتب_تريس_بالانسيد_نيويك_تري` | `splitp.trees.balanced_newick_tree` | دالة |
| `سبليتب_سبليتس_فورمات_قسّم` | `splitp.splits.format_split` | دالة |
| `سبليتب_سبليتس_قسّم_بالانك` | `splitp.splits.split_balance` | دالة |
| `سبليتب_سبليتس_كل_سبليتس` | `splitp.splits.all_splits` | دالة |
| `سبليتب_سكوانجليس_سكوانجل_يفالواتور` | `splitp.squangles.SquangleEvaluator` | دالة |
| `سبليتب_سكوانجليس_سكوانجل_يفالواتور_إلى_باتيرن` | `splitp.squangles.SquangleEvaluator.to_pattern` | دالة |
| `سبليتب_سكوانجليس_سكوانجل_يفالواتور_إلى_صحيح` | `splitp.squangles.SquangleEvaluator.to_int` | دالة |
| `سبليتب_سكوانجليس_سكوانجل_يفالواتور_اقرأ_كثير_حدود` | `splitp.squangles.SquangleEvaluator.read_polynomial` | دالة |
| `سبليتب_سكوانجليس_سكوانجل_يفالواتور_ترانسفورميد_بروب_ديست` | `splitp.squangles.SquangleEvaluator.transformed_prob_dist` | دالة |
| `سبليتب_سكوانجليس_سكوانجل_يفالواتور_جلب_بولينوميالس` | `splitp.squangles.SquangleEvaluator.get_polynomials` | دالة |
| `سبليتب_سكوانجليس_سكوانجل_يفالواتور_يفالوات_كثير_حدود` | `splitp.squangles.SquangleEvaluator.evaluate_polynomial` | دالة |
| `سبليتب_سيمولاتيون_جلب_باتيرن_بروبابيليتيس` | `splitp.simulation.get_pattern_probabilities` | دالة |
| `سبليتب_سيمولاتيون_جينيرات_اليجنمينت` | `splitp.simulation.generate_alignment` | دالة |
| `سبليتب_سيمولاتيون_دراو_فروم_مولتينوميال` | `splitp.simulation.draw_from_multinomial` | دالة |
| `سبليتب_سيمولاتيون_يفولف_باتيرن` | `splitp.simulation.evolve_pattern` | دالة |
| `سبليتب_فيلوجيني_فيلوجيني` | `splitp.phylogeny.Phylogeny` | دالة |
| `سبليتب_فيلوجيني_فيلوجيني_جلب_بارينت` | `splitp.phylogeny.Phylogeny.get_parent` | دالة |
| `سبليتب_فيلوجيني_فيلوجيني_جلب_تاكسا` | `splitp.phylogeny.Phylogeny.get_taxa` | دالة |
| `سبليتب_فيلوجيني_فيلوجيني_جلب_ديسيندانتس` | `splitp.phylogeny.Phylogeny.get_descendants` | دالة |
| `سبليتب_فيلوجيني_فيلوجيني_جلب_نوم_تاكسا` | `splitp.phylogeny.Phylogeny.get_num_taxa` | دالة |
| `سبليتب_فيلوجيني_فيلوجيني_جلب_نوم_نوديس` | `splitp.phylogeny.Phylogeny.get_num_nodes` | دالة |
| `سبليتب_فيلوجيني_فيلوجيني_دراو` | `splitp.phylogeny.Phylogeny.draw` | دالة |
| `سبليتب_فيلوجيني_فيلوجيني_روت` | `splitp.phylogeny.Phylogeny.root` | دالة |
| `سبليتب_فيلوجيني_فيلوجيني_سبليتس` | `splitp.phylogeny.Phylogeny.splits` | دالة |
| `سبليتب_فيلوجيني_فيلوجيني_فورمات_قسّم` | `splitp.phylogeny.Phylogeny.format_split` | دالة |
| `سبليتب_فيلوجيني_فيلوجيني_نود_فهرس` | `splitp.phylogeny.Phylogeny.node_index` | دالة |
| `سبليتب_فيلوجيني_فيلوجيني_نوديس` | `splitp.phylogeny.Phylogeny.nodes` | دالة |
| `سبليتب_فيلوجيني_فيلوجيني_هل_روت` | `splitp.phylogeny.Phylogeny.is_root` | دالة |
| `سبليتب_فيلوجيني_فيلوجيني_هل_ليف` | `splitp.phylogeny.Phylogeny.is_leaf` | دالة |
| `سبليتب_فيلوجيني_فيلوجيني_ونروتيد_نيتوركس_جراف` | `splitp.phylogeny.Phylogeny.unrooted_networkx_graph` | دالة |
| `سبليتب_فيلوجينيتيكس_JC_كوريكتيد_ديستانك_ماتريكس` | `splitp.phylogenetics.JC_corrected_distance_matrix` | دالة |
| `سبليتب_فيلوجينيتيكس_اربط_نوديس` | `splitp.phylogenetics.join_nodes` | دالة |
| `سبليتب_فيلوجينيتيكس_بارسيموني_سكور` | `splitp.phylogenetics.parsimony_score` | دالة |
| `سبليتب_فيلوجينيتيكس_تري_فروم_سبليتس` | `splitp.phylogenetics.tree_from_splits` | دالة |
| `سبليتب_فيلوجينيتيكس_ديستانك_ماتريكس` | `splitp.phylogenetics.distance_matrix` | دالة |
| `سبليتب_فيلوجينيتيكس_ستار_تري` | `splitp.phylogenetics.star_tree` | دالة |
| `سبليتب_فيلوجينيتيكس_فلاتينينج_رانك_1_ابروكسيماتيون` | `splitp.phylogenetics.flattening_rank_1_approximation` | دالة |
| `سبليتب_فيلوجينيتيكس_فلاتينينج_رانك_1_ابروكسيماتيون_ديفيرجينك` | `splitp.phylogenetics.flattening_rank_1_approximation_divergence` | دالة |
| `سبليتب_فيلوجينيتيكس_فلاتينينج_رانك_ك_ابروكسيماتيون` | `splitp.phylogenetics.flattening_rank_k_approximation` | دالة |
| `سبليتب_فيلوجينيتيكس_قسّم_تري_بارسيموني` | `splitp.phylogenetics.split_tree_parsimony` | دالة |
| `سبليتب_فيلوجينيتيكس_قسّم_سكور` | `splitp.phylogenetics.split_score` | دالة |
| `سبليتب_فيلوجينيتيكس_ميدبوينت_روتينج` | `splitp.phylogenetics.midpoint_rooting` | دالة |
| `سبليتب_فيلوجينيتيكس_نيغباور_جوينينج` | `splitp.phylogenetics.neighbour_joining` | دالة |
| `سبليتب_فيلوجينيتيكس_نيويك_نص_فروم_سبليتس` | `splitp.phylogenetics.newick_string_from_splits` | دالة |
| `سبليتب_فيلوجينيتيكس_هارتيجان_الجوريثم` | `splitp.phylogenetics.hartigan_algorithm` | دالة |
| `سبليتب_فيلوجينيتيكس_يريكسون_SVD` | `splitp.phylogenetics.erickson_SVD` | دالة |
| `سبليتب_فيلوجينيتيكس_يوكليدين_قسّم_ديستانك` | `splitp.phylogenetics.euclidean_split_distance` | دالة |
| `سبليتب_كونستروكتيونس_سوبفلاتينينج` | `splitp.constructions.subflattening` | دالة |
| `سبليتب_كونستروكتيونس_فلاتينينج` | `splitp.constructions.flattening` | دالة |
| `سبليتب_ماتريكس_فروبينيوس_نورم` | `splitp.matrix.frobenius_norm` | دالة |
| `سبليتب_ماتريكس_هل_سبارس` | `splitp.matrix.is_sparse` | دالة |
| `سبليتب_موديل_GTR` | `splitp.model.GTR` | دالة |
| `سبليتب_موديل_GTR_جوكيس_كانتور` | `splitp.model.GTR.JukesCantor` | دالة |
| `سبليتب_موديل_GTR_كيمورا` | `splitp.model.GTR.Kimura` | دالة |
| `سبليتب_موديل_موديل` | `splitp.model.model` | دالة |
| `سبليتب_موديل_موديل_ترانسيتيون_ماتريكس` | `splitp.model.model.transition_matrix` | دالة |
| `سبليتب_ينومس_دراو_فورمات` | `splitp.enums.DrawFormat` | دالة |
| `سبليتب_ينومس_فلات_فورمات` | `splitp.enums.FlatFormat` | دالة |
| `سبليتب_ينومس_موديل` | `splitp.enums.Model` | دالة |
| `سبليتب_ينومس_ميثود` | `splitp.enums.Method` | دالة |
