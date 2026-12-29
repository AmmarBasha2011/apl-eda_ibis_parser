Last updated: 2026-12-08

# مكتبة eda_ibis_parser للغة APL

مكتبة ibis_parser للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `ibis_parser`.

## التثبيت

```
عمار مكتبة تحميل eda_ibis_parser
```

أو من داخل مشروعك:

```apl
استورد ibis_parser
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `ibis_parser`، فلازم تكون متسطبة:

```
pip install eda-ibis-parser
```

## الكلمات اللي بتضيفها

**52 عنصراً عربياً** (الدوال: 52، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `يبيس_بارسير_بارسير_IBIS_بارسير` | `ibis_parser.parser.IBISParser` | دالة |
| `يبيس_بارسير_بارسير_IBIS_بارسير_برينتير` | `ibis_parser.parser.IBISParser.printer` | دالة |
| `يبيس_بارسير_بارسير_IBIS_بارسير_دومبير` | `ibis_parser.parser.IBISParser.dumper` | دالة |
| `يبيس_بارسير_بارسير_IBIS_بارسير_ريدير` | `ibis_parser.parser.IBISParser.reader` | دالة |
| `يبيس_بارسير_بارسير_IBIS_بارسير_نص_2_عشري` | `ibis_parser.parser.IBISParser.string2float` | دالة |
| `يبيس_بارسير_بارسير_IBIS_بارسير_هل_رقم` | `ibis_parser.parser.IBISParser.is_number` | دالة |
| `يبيس_بارسير_بارسير_IBIS_بلوك` | `ibis_parser.parser.IBISBlock` | دالة |
| `يبيس_بارسير_بارسير_IBIS_بلوك_برينتير` | `ibis_parser.parser.IBISBlock.printer` | دالة |
| `يبيس_بارسير_بارسير_IBIS_بلوك_جلب_نود` | `ibis_parser.parser.IBISBlock.get_node` | دالة |
| `يبيس_بارسير_بارسير_IBIS_بلوك_دومبير` | `ibis_parser.parser.IBISBlock.dumper` | دالة |
| `يبيس_بارسير_بارسير_IBIS_بلوك_قائمة_نوديس` | `ibis_parser.parser.IBISBlock.list_nodes` | دالة |
| `يبيس_بارسير_بارسير_IBIS_خطأ` | `ibis_parser.parser.IBISError` | دالة |
| `يبيس_بارسير_بارسير_IBIS_نود` | `ibis_parser.parser.IBISNode` | دالة |
| `يبيس_بارسير_بارسير_IBIS_نود_برينت_كونتينت` | `ibis_parser.parser.IBISNode.print_content` | دالة |
| `يبيس_بارسير_بارسير_IBIS_نود_جلب` | `ibis_parser.parser.IBISNode.get` | دالة |
| `يبيس_بارسير_بارسير_IBIS_نود_دومبير` | `ibis_parser.parser.IBISNode.dumper` | دالة |
| `يبيس_بارسير_بارسير_IV_تابل_بلوك` | `ibis_parser.parser.IVTableBlock` | دالة |
| `يبيس_بارسير_بارسير_VT_تابل_بلوك` | `ibis_parser.parser.VTTableBlock` | دالة |
| `يبيس_بارسير_بارسير_تابل_نود` | `ibis_parser.parser.TableNode` | دالة |
| `يبيس_بارسير_بارسير_تابل_نود_ألحق` | `ibis_parser.parser.TableNode.append` | دالة |
| `يبيس_بارسير_بارسير_تابل_نود_برينت_كونتينت` | `ibis_parser.parser.TableNode.print_content` | دالة |
| `يبيس_بارسير_بارسير_تابل_نود_جلب` | `ibis_parser.parser.TableNode.get` | دالة |
| `يبيس_بارسير_بارسير_تابل_نود_ضبط_كل_روس` | `ibis_parser.parser.TableNode.set_all_rows` | دالة |
| `يبيس_بارسير_بارسير_تيتليد_موديل_بلوك` | `ibis_parser.parser.TitledModelBlock` | دالة |
| `يبيس_بارسير_بارسير_تيتليد_مولتي_سطر_بارام_بلوك` | `ibis_parser.parser.TitledMultiLineParamBlock` | دالة |
| `يبيس_بارسير_بارسير_تيتليد_نص_بلوك` | `ibis_parser.parser.TitledTextBlock` | دالة |
| `يبيس_بارسير_بارسير_سباك_سيجن_نص_نود` | `ibis_parser.parser.SpaceSignStrNode` | دالة |
| `يبيس_بارسير_بارسير_سباك_سيجن_نص_نود_برينت_كونتينت` | `ibis_parser.parser.SpaceSignStrNode.print_content` | دالة |
| `يبيس_بارسير_بارسير_سينجل_سطر_بارام_بلوك` | `ibis_parser.parser.SingleLineParamBlock` | دالة |
| `يبيس_بارسير_بارسير_فار_كولومن_تابل_بلوك` | `ibis_parser.parser.VarColumnTableBlock` | دالة |
| `يبيس_بارسير_بارسير_قاموس_نود` | `ibis_parser.parser.DictNode` | دالة |
| `يبيس_بارسير_بارسير_قاموس_نود_برينت_كونتينت` | `ibis_parser.parser.DictNode.print_content` | دالة |
| `يبيس_بارسير_بارسير_قاموس_نود_جلب` | `ibis_parser.parser.DictNode.get` | دالة |
| `يبيس_بارسير_بارسير_كومينت_بلوك` | `ibis_parser.parser.CommentBlock` | دالة |
| `يبيس_بارسير_بارسير_كومينت_نص_نود` | `ibis_parser.parser.CommentStrNode` | دالة |
| `يبيس_بارسير_بارسير_كومينت_نص_نود_برينت_كونتينت` | `ibis_parser.parser.CommentStrNode.print_content` | دالة |
| `يبيس_بارسير_بارسير_مولتي_سطر_بارام_بلوك` | `ibis_parser.parser.MultiLineParamBlock` | دالة |
| `يبيس_بارسير_بارسير_نافيجاتيون` | `ibis_parser.parser.Navigation` | دالة |
| `يبيس_بارسير_بارسير_نافيجاتيون_جلب_بلوك` | `ibis_parser.parser.Navigation.get_block` | دالة |
| `يبيس_بارسير_بارسير_نافيجاتيون_جلب_بلوكس` | `ibis_parser.parser.Navigation.get_blocks` | دالة |
| `يبيس_بارسير_بارسير_نص_بلوك` | `ibis_parser.parser.TextBlock` | دالة |
| `يبيس_بارسير_بارسير_نص_نود` | `ibis_parser.parser.StrNode` | دالة |
| `يبيس_بارسير_بارسير_نص_نود_ألحق` | `ibis_parser.parser.StrNode.append` | دالة |
| `يبيس_بارسير_بارسير_نص_نود_برينت_كونتينت` | `ibis_parser.parser.StrNode.print_content` | دالة |
| `يبيس_بارسير_بارسير_وراب_نص_بلوك` | `ibis_parser.parser.WrapTextBlock` | دالة |
| `يبيس_بارسير_بارسير_وراب_نص_نود` | `ibis_parser.parser.WrapStrNode` | دالة |
| `يبيس_بارسير_بارسير_وراب_نص_نود_برينت_كونتينت` | `ibis_parser.parser.WrapStrNode.print_content` | دالة |
| `يبيس_بارسير_بارسير_وراب_يندينت_نص_بلوك` | `ibis_parser.parser.WrapIndentTextBlock` | دالة |
| `يبيس_بارسير_بارسير_وراب_يندينت_نص_نود` | `ibis_parser.parser.WrapIndentStrNode` | دالة |
| `يبيس_بارسير_بارسير_وراب_يندينت_نص_نود_برينت_كونتينت` | `ibis_parser.parser.WrapIndentStrNode.print_content` | دالة |
| `يبيس_بارسير_بارسير_يق_سيجن_نص_نود` | `ibis_parser.parser.EqSignStrNode` | دالة |
| `يبيس_بارسير_بارسير_يق_سيجن_نص_نود_برينت_كونتينت` | `ibis_parser.parser.EqSignStrNode.print_content` | دالة |
