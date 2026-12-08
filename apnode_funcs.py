"""مولّد تلقائياً — مكتبة apnode لـ APL.

مكتبة apnode للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية apnode، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

APNODE_FUNCS = {
    "ابنود_ريجيكسب_ريجيكسب": "apnode.regexp.Regexp",
    "ابنود_ريجيكسب_ريجيكسب_جد_طبّق": "apnode.regexp.Regexp.find_map",
    "ابنود_ريجيكسب_ريجيكسب_هل_طابق": "apnode.regexp.Regexp.is_match",
    "ابنود_ريجيكسب_ريجيكسب_هل_طابق_2": "apnode.regexp.Regexp.is_match2",
    "ابنود_قيمة_إنشاء_قيمة": "apnode.value.create_value",
    "ابنود_قيمة_قيمة": "apnode.value.Value",
    "ابنود_قيمة_قيمة_إلى_ريج": "apnode.value.Value.to_reg",
    "ابنود_قيمة_قيمة_إلى_صحيح": "apnode.value.Value.to_int",
    "ابنود_قيمة_قيمة_إلى_عشري": "apnode.value.Value.to_float",
    "ابنود_قيمة_قيمة_إلى_عشري_ويث_ير": "apnode.value.Value.to_float_with_err",
    "ابنود_قيمة_قيمة_إلى_نص": "apnode.value.Value.to_str",
    "ابنود_قيمة_قيمة_ستريب": "apnode.value.Value.strip",
    "ابنود_قيمة_قيمة_قسّم_حسب_سباك": "apnode.value.Value.split_by_space",
    "ابنود_نود_إنشاء_نود": "apnode.node.create_node",
    "ابنود_نود_جلب_قاموس_ويث_وك": "apnode.node.get_dict_with_ok",
    "ابنود_نود_قائمة_إلى_نود": "apnode.node.list_to_node",
    "ابنود_نود_نص_إلى_نود_تري": "apnode.node.string_to_node_tree",
    "ابنود_نود_نص_إلى_يندينت_نود": "apnode.node.string_to_indent_node",
    "ابنود_نود_نود": "apnode.node.Node",
    "ابنود_نود_نود_امسح_تشيلدرين": "apnode.node.Node.clear_children",
    "ابنود_نود_نود_انسخ": "apnode.node.Node.copy",
    "ابنود_نود_نود_برون": "apnode.node.Node.prune",
    "ابنود_نود_نود_تشيلدرين_إلى_تابل": "apnode.node.Node.children_to_table",
    "ابنود_نود_نود_تشيلدرين_إلى_نص": "apnode.node.Node.children_to_string",
    "ابنود_نود_نود_جد_تشيلدرين_معلومات_قيم": "apnode.node.Node.find_children_info_values",
    "ابنود_نود_نود_جد_تشيلدرين_معلومات_قيمة": "apnode.node.Node.find_children_info_value",
    "ابنود_نود_نود_جد_تشيلدرين_معلومات_نوديس": "apnode.node.Node.find_children_info_nodes",
    "ابنود_نود_نود_جلب_تشيلد_حسب_اسم": "apnode.node.Node.get_child_by_name",
    "ابنود_نود_نود_جلب_تشيلد_حسب_قيمة": "apnode.node.Node.get_child_by_value",
    "ابنود_نود_نود_جلب_تشيلد_حسب_قيمة_يكسب": "apnode.node.Node.get_child_by_value_exp",
    "ابنود_نود_نود_جلب_تشيلدرين_حسب_اسم": "apnode.node.Node.get_children_by_name",
    "ابنود_نود_نود_جلب_معلومات": "apnode.node.Node.get_info",
    "ابنود_نود_نود_ريكالكولات_ليفيل": "apnode.node.Node.recalculate_level",
    "ابنود_نود_نود_شريحة_تشيلدرين": "apnode.node.Node.slice_children",
    "ابنود_نود_نود_ضبط_اسم": "apnode.node.Node.set_name",
    "ابنود_نود_نود_ضبط_قيمة": "apnode.node.Node.set_value",
    "ابنود_نود_نود_قسّم_تشيلدرين": "apnode.node.Node.split_children",
    "ابنود_نود_نود_يحتوي": "apnode.node.Node.contain",
    "ابنود_نود_نود_يحتوي_سطر": "apnode.node.Node.contain_line",
    "ابنود_نود_نود_يكستراكت_قيمة": "apnode.node.Node.extract_value",
    "ابنود_نود_نود_يكستراكت_قيمة_معلومات": "apnode.node.Node.extract_value_info",
    "ابنود_نود_نود_يكستراكت_قيمة_معلومات_حسب_فونك": "apnode.node.Node.extract_value_info_by_func",
}

APNODE_CONSTS = {
}

IMPORT_MODULES = ['apnode', 'apnode.node', 'apnode.regexp', 'apnode.value']
IMPORT_CHECK = r"(?<![\w.])(?:apnode)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

APNODE_HELP = [
    "# apnode - مكتبة apnode للغة APL",
]

_APNODE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _apnode_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in APNODE_CONSTS:
        return APNODE_CONSTS[word]
    if word in APNODE_FUNCS:
        return APNODE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def APNODE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _APNODE_TOKEN.sub(_apnode_replace, text)
