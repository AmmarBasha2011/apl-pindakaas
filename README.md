Last updated: 2026-12-17

# مكتبة pindakaas للغة APL

مكتبة pindakaas للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pindakaas`.

## التثبيت

```
عمار مكتبة تحميل pindakaas
```

أو من داخل مشروعك:

```apl
استورد pindakaas
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pindakaas`، فلازم تكون متسطبة:

```
pip install pindakaas
```

## الكلمات اللي بتضيفها

**56 عنصراً عربياً** (الدوال: 56، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بينداكاس_سولفير_ستاتوس` | `pindakaas.solver.Status` | دالة |
| `بينداكاس_سولفير_سولفير` | `pindakaas.solver.Solver` | دالة |
| `بينداكاس_سولفير_سولفير_سولف` | `pindakaas.solver.Solver.solve` | دالة |
| `بينداكاس_سولفير_كا_دي_كا_L` | `pindakaas.solver.CaDiCaL` | دالة |
| `بينداكاس_سولفير_كا_دي_كا_L_أضف_كلاوس` | `pindakaas.solver.CaDiCaL.add_clause` | دالة |
| `بينداكاس_سولفير_كا_دي_كا_L_أضف_ينكودينج` | `pindakaas.solver.CaDiCaL.add_encoding` | دالة |
| `بينداكاس_سولفير_كا_دي_كا_L_جديد_فار_مدى` | `pindakaas.solver.CaDiCaL.new_var_range` | دالة |
| `بينداكاس_سولفير_كيسات` | `pindakaas.solver.Kissat` | دالة |
| `بينداكاس_سولفير_كيسات_أضف_كلاوس` | `pindakaas.solver.Kissat.add_clause` | دالة |
| `بينداكاس_سولفير_كيسات_أضف_ينكودينج` | `pindakaas.solver.Kissat.add_encoding` | دالة |
| `بينداكاس_سولفير_كيسات_جديد_فار_مدى` | `pindakaas.solver.Kissat.new_var_range` | دالة |
| `بينداكاس_سولفير_ميني_سات` | `pindakaas.solver.MiniSat` | دالة |
| `بينداكاس_سولفير_ميني_سات_أضف_كلاوس` | `pindakaas.solver.MiniSat.add_clause` | دالة |
| `بينداكاس_سولفير_ميني_سات_أضف_ينكودينج` | `pindakaas.solver.MiniSat.add_encoding` | دالة |
| `بينداكاس_سولفير_ميني_سات_جديد_فار_مدى` | `pindakaas.solver.MiniSat.new_var_range` | دالة |
| `بينداكاس_سولفير_نتيجة` | `pindakaas.solver.Result` | دالة |
| `بينداكاس_سولفير_نتيجة_فيليد` | `pindakaas.solver.Result.failed` | دالة |
| `بينداكاس_سولفير_نتيجة_قيمة` | `pindakaas.solver.Result.value` | دالة |
| `بينداكاس_صحيح_فار` | `pindakaas.IntVar` | دالة |
| `بينداكاس_صحيح_فار_أدنى` | `pindakaas.IntVar.min` | دالة |
| `بينداكاس_صحيح_فار_أقصى` | `pindakaas.IntVar.max` | دالة |
| `بينداكاس_صحيح_فار_عند_ليست` | `pindakaas.IntVar.at_least` | دالة |
| `بينداكاس_صحيح_فار_عند_موست` | `pindakaas.IntVar.at_most` | دالة |
| `بينداكاس_صحيح_فار_قيمة` | `pindakaas.IntVar.value` | دالة |
| `بينداكاس_صحيح_فار_كارد` | `pindakaas.IntVar.card` | دالة |
| `بينداكاس_صحيح_فار_كونسترين` | `pindakaas.IntVar.constrain` | دالة |
| `بينداكاس_صحيح_فار_يكوالس` | `pindakaas.IntVar.equals` | دالة |
| `بينداكاس_فورمولا` | `pindakaas.Formula` | دالة |
| `بينداكاس_فورمولا_يمبليد_حسب` | `pindakaas.Formula.implied_by` | دالة |
| `بينداكاس_ليت` | `pindakaas.Lit` | دالة |
| `بينداكاس_ليت_فار` | `pindakaas.Lit.var` | دالة |
| `بينداكاس_ليت_فروم_راو` | `pindakaas.Lit.from_raw` | دالة |
| `بينداكاس_ليت_هل_نيجاتيد` | `pindakaas.Lit.is_negated` | دالة |
| `بينداكاس_ونساتيسفيابل` | `pindakaas.Unsatisfiable` | دالة |
| `بينداكاس_ينفاليد_ينكودير` | `pindakaas.InvalidEncoder` | دالة |
| `بينداكاس_ينكودير` | `pindakaas.Encoder` | دالة |
| `بينداكاس_ينكودينج_CNF` | `pindakaas.encoding.CNF` | دالة |
| `بينداكاس_ينكودينج_CNF_أضف_كلاوس` | `pindakaas.encoding.CNF.add_clause` | دالة |
| `بينداكاس_ينكودينج_CNF_أضف_ينكودينج` | `pindakaas.encoding.CNF.add_encoding` | دالة |
| `بينداكاس_ينكودينج_CNF_إلى_ديماكس` | `pindakaas.encoding.CNF.to_dimacs` | دالة |
| `بينداكاس_ينكودينج_CNF_جديد_فار_مدى` | `pindakaas.encoding.CNF.new_var_range` | دالة |
| `بينداكاس_ينكودينج_CNF_فاريابليس` | `pindakaas.encoding.CNF.variables` | دالة |
| `بينداكاس_ينكودينج_CNF_كلاوسيس` | `pindakaas.encoding.CNF.clauses` | دالة |
| `بينداكاس_ينكودينج_WCNF` | `pindakaas.encoding.WCNF` | دالة |
| `بينداكاس_ينكودينج_WCNF_أضف_ويغتيد_كلاوس` | `pindakaas.encoding.WCNF.add_weighted_clause` | دالة |
| `بينداكاس_ينكودينج_WCNF_ويغتيد_كلاوسيس` | `pindakaas.encoding.WCNF.weighted_clauses` | دالة |
| `بينداكاس_ينكودينج_كلاوس_داتاباس` | `pindakaas.encoding.ClauseDatabase` | دالة |
| `بينداكاس_ينكودينج_كلاوس_داتاباس_أضف_كلاوس` | `pindakaas.encoding.ClauseDatabase.add_clause` | دالة |
| `بينداكاس_ينكودينج_كلاوس_داتاباس_أضف_ينكودينج` | `pindakaas.encoding.ClauseDatabase.add_encoding` | دالة |
| `بينداكاس_ينكودينج_كلاوس_داتاباس_جديد_صحيح_فار` | `pindakaas.encoding.ClauseDatabase.new_int_var` | دالة |
| `بينداكاس_ينكودينج_كلاوس_داتاباس_جديد_فار` | `pindakaas.encoding.ClauseDatabase.new_var` | دالة |
| `بينداكاس_ينكودينج_كلاوس_داتاباس_جديد_فار_مدى` | `pindakaas.encoding.ClauseDatabase.new_var_range` | دالة |
| `بينداكاس_ينكودينج_كلاوس_داتاباس_جديد_فارس` | `pindakaas.encoding.ClauseDatabase.new_vars` | دالة |
| `بينداكاس_ينكودينج_كلاوس_داتاباس_صحيح_فار_فروم_بيناري_ليتيرالس` | `pindakaas.encoding.ClauseDatabase.int_var_from_binary_literals` | دالة |
| `بينداكاس_ينكودينج_كلاوس_داتاباس_صحيح_فار_فروم_ديريكت_ليتيرالس` | `pindakaas.encoding.ClauseDatabase.int_var_from_direct_literals` | دالة |
| `بينداكاس_ينكودينج_كلاوس_داتاباس_صحيح_فار_فروم_وردير_ليتيرالس` | `pindakaas.encoding.ClauseDatabase.int_var_from_order_literals` | دالة |
