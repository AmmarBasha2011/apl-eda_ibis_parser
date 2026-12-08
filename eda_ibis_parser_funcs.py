"""مولّد تلقائياً — مكتبة eda_ibis_parser لـ APL.

مكتبة ibis_parser للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ibis_parser، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

EDA_IBIS_PARSER_FUNCS = {
    "يبيس_بارسير_بارسير_IBIS_بارسير": "ibis_parser.parser.IBISParser",
    "يبيس_بارسير_بارسير_IBIS_بارسير_برينتير": "ibis_parser.parser.IBISParser.printer",
    "يبيس_بارسير_بارسير_IBIS_بارسير_دومبير": "ibis_parser.parser.IBISParser.dumper",
    "يبيس_بارسير_بارسير_IBIS_بارسير_ريدير": "ibis_parser.parser.IBISParser.reader",
    "يبيس_بارسير_بارسير_IBIS_بارسير_نص_2_عشري": "ibis_parser.parser.IBISParser.string2float",
    "يبيس_بارسير_بارسير_IBIS_بارسير_هل_رقم": "ibis_parser.parser.IBISParser.is_number",
    "يبيس_بارسير_بارسير_IBIS_بلوك": "ibis_parser.parser.IBISBlock",
    "يبيس_بارسير_بارسير_IBIS_بلوك_برينتير": "ibis_parser.parser.IBISBlock.printer",
    "يبيس_بارسير_بارسير_IBIS_بلوك_جلب_نود": "ibis_parser.parser.IBISBlock.get_node",
    "يبيس_بارسير_بارسير_IBIS_بلوك_دومبير": "ibis_parser.parser.IBISBlock.dumper",
    "يبيس_بارسير_بارسير_IBIS_بلوك_قائمة_نوديس": "ibis_parser.parser.IBISBlock.list_nodes",
    "يبيس_بارسير_بارسير_IBIS_خطأ": "ibis_parser.parser.IBISError",
    "يبيس_بارسير_بارسير_IBIS_نود": "ibis_parser.parser.IBISNode",
    "يبيس_بارسير_بارسير_IBIS_نود_برينت_كونتينت": "ibis_parser.parser.IBISNode.print_content",
    "يبيس_بارسير_بارسير_IBIS_نود_جلب": "ibis_parser.parser.IBISNode.get",
    "يبيس_بارسير_بارسير_IBIS_نود_دومبير": "ibis_parser.parser.IBISNode.dumper",
    "يبيس_بارسير_بارسير_IV_تابل_بلوك": "ibis_parser.parser.IVTableBlock",
    "يبيس_بارسير_بارسير_VT_تابل_بلوك": "ibis_parser.parser.VTTableBlock",
    "يبيس_بارسير_بارسير_تابل_نود": "ibis_parser.parser.TableNode",
    "يبيس_بارسير_بارسير_تابل_نود_ألحق": "ibis_parser.parser.TableNode.append",
    "يبيس_بارسير_بارسير_تابل_نود_برينت_كونتينت": "ibis_parser.parser.TableNode.print_content",
    "يبيس_بارسير_بارسير_تابل_نود_جلب": "ibis_parser.parser.TableNode.get",
    "يبيس_بارسير_بارسير_تابل_نود_ضبط_كل_روس": "ibis_parser.parser.TableNode.set_all_rows",
    "يبيس_بارسير_بارسير_تيتليد_موديل_بلوك": "ibis_parser.parser.TitledModelBlock",
    "يبيس_بارسير_بارسير_تيتليد_مولتي_سطر_بارام_بلوك": "ibis_parser.parser.TitledMultiLineParamBlock",
    "يبيس_بارسير_بارسير_تيتليد_نص_بلوك": "ibis_parser.parser.TitledTextBlock",
    "يبيس_بارسير_بارسير_سباك_سيجن_نص_نود": "ibis_parser.parser.SpaceSignStrNode",
    "يبيس_بارسير_بارسير_سباك_سيجن_نص_نود_برينت_كونتينت": "ibis_parser.parser.SpaceSignStrNode.print_content",
    "يبيس_بارسير_بارسير_سينجل_سطر_بارام_بلوك": "ibis_parser.parser.SingleLineParamBlock",
    "يبيس_بارسير_بارسير_فار_كولومن_تابل_بلوك": "ibis_parser.parser.VarColumnTableBlock",
    "يبيس_بارسير_بارسير_قاموس_نود": "ibis_parser.parser.DictNode",
    "يبيس_بارسير_بارسير_قاموس_نود_برينت_كونتينت": "ibis_parser.parser.DictNode.print_content",
    "يبيس_بارسير_بارسير_قاموس_نود_جلب": "ibis_parser.parser.DictNode.get",
    "يبيس_بارسير_بارسير_كومينت_بلوك": "ibis_parser.parser.CommentBlock",
    "يبيس_بارسير_بارسير_كومينت_نص_نود": "ibis_parser.parser.CommentStrNode",
    "يبيس_بارسير_بارسير_كومينت_نص_نود_برينت_كونتينت": "ibis_parser.parser.CommentStrNode.print_content",
    "يبيس_بارسير_بارسير_مولتي_سطر_بارام_بلوك": "ibis_parser.parser.MultiLineParamBlock",
    "يبيس_بارسير_بارسير_نافيجاتيون": "ibis_parser.parser.Navigation",
    "يبيس_بارسير_بارسير_نافيجاتيون_جلب_بلوك": "ibis_parser.parser.Navigation.get_block",
    "يبيس_بارسير_بارسير_نافيجاتيون_جلب_بلوكس": "ibis_parser.parser.Navigation.get_blocks",
    "يبيس_بارسير_بارسير_نص_بلوك": "ibis_parser.parser.TextBlock",
    "يبيس_بارسير_بارسير_نص_نود": "ibis_parser.parser.StrNode",
    "يبيس_بارسير_بارسير_نص_نود_ألحق": "ibis_parser.parser.StrNode.append",
    "يبيس_بارسير_بارسير_نص_نود_برينت_كونتينت": "ibis_parser.parser.StrNode.print_content",
    "يبيس_بارسير_بارسير_وراب_نص_بلوك": "ibis_parser.parser.WrapTextBlock",
    "يبيس_بارسير_بارسير_وراب_نص_نود": "ibis_parser.parser.WrapStrNode",
    "يبيس_بارسير_بارسير_وراب_نص_نود_برينت_كونتينت": "ibis_parser.parser.WrapStrNode.print_content",
    "يبيس_بارسير_بارسير_وراب_يندينت_نص_بلوك": "ibis_parser.parser.WrapIndentTextBlock",
    "يبيس_بارسير_بارسير_وراب_يندينت_نص_نود": "ibis_parser.parser.WrapIndentStrNode",
    "يبيس_بارسير_بارسير_وراب_يندينت_نص_نود_برينت_كونتينت": "ibis_parser.parser.WrapIndentStrNode.print_content",
    "يبيس_بارسير_بارسير_يق_سيجن_نص_نود": "ibis_parser.parser.EqSignStrNode",
    "يبيس_بارسير_بارسير_يق_سيجن_نص_نود_برينت_كونتينت": "ibis_parser.parser.EqSignStrNode.print_content",
}

EDA_IBIS_PARSER_CONSTS = {
}

IMPORT_MODULES = ['ibis_parser', 'ibis_parser.parser']
IMPORT_CHECK = r"(?<![\w.])(?:ibis_parser)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

EDA_IBIS_PARSER_HELP = [
    "# eda_ibis_parser - مكتبة ibis_parser للغة APL",
]

_EDA_IBIS_PARSER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _eda_ibis_parser_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in EDA_IBIS_PARSER_CONSTS:
        return EDA_IBIS_PARSER_CONSTS[word]
    if word in EDA_IBIS_PARSER_FUNCS:
        return EDA_IBIS_PARSER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def EDA_IBIS_PARSER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _EDA_IBIS_PARSER_TOKEN.sub(_eda_ibis_parser_replace, text)
