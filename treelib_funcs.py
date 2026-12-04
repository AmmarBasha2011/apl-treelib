"""مولّد تلقائياً — مكتبة treelib لـ APL.

مكتبة treelib للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية treelib، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TREELIB_FUNCS = {
    "تريليب_تري_تري": "treelib.tree.Tree",
    "تريليب_تري_تري_أضف_نود": "treelib.tree.Tree.add_node",
    "تريليب_تري_تري_إلى_جرافيز": "treelib.tree.Tree.to_graphviz",
    "تريليب_تري_تري_إلى_جسون": "treelib.tree.Tree.to_json",
    "تريليب_تري_تري_إلى_قاموس": "treelib.tree.Tree.to_dict",
    "تريليب_تري_تري_إنشاء_نود": "treelib.tree.Tree.create_node",
    "تريليب_تري_تري_احذف_سوبتري": "treelib.tree.Tree.remove_subtree",
    "تريليب_تري_تري_احذف_نود": "treelib.tree.Tree.remove_node",
    "تريليب_تري_تري_انسيستور": "treelib.tree.Tree.ancestor",
    "تريليب_تري_تري_باثس_إلى_ليفيس": "treelib.tree.Tree.paths_to_leaves",
    "تريليب_تري_تري_بارينت": "treelib.tree.Tree.parent",
    "تريليب_تري_تري_باست": "treelib.tree.Tree.paste",
    "تريليب_تري_تري_تشيلدرين": "treelib.tree.Tree.children",
    "تريليب_تري_تري_جلب_نود": "treelib.tree.Tree.get_node",
    "تريليب_تري_تري_حجم": "treelib.tree.Tree.size",
    "تريليب_تري_تري_حدّث_نود": "treelib.tree.Tree.update_node",
    "تريليب_تري_تري_ديبث": "treelib.tree.Tree.depth",
    "تريليب_تري_تري_رسيرتش": "treelib.tree.Tree.rsearch",
    "تريليب_تري_تري_ساف_2_ملف": "treelib.tree.Tree.save2file",
    "تريليب_تري_تري_سوبتري": "treelib.tree.Tree.subtree",
    "تريليب_تري_تري_سيبلينجس": "treelib.tree.Tree.siblings",
    "تريليب_تري_تري_شو": "treelib.tree.Tree.show",
    "تريليب_تري_تري_صفّي_نوديس": "treelib.tree.Tree.filter_nodes",
    "تريليب_تري_تري_فروم_طبّق": "treelib.tree.Tree.from_map",
    "تريليب_تري_تري_كل_نوديس": "treelib.tree.Tree.all_nodes",
    "تريليب_تري_تري_كل_نوديس_يتر": "treelib.tree.Tree.all_nodes_itr",
    "تريليب_تري_تري_ليفيس": "treelib.tree.Tree.leaves",
    "تريليب_تري_تري_ليفيل": "treelib.tree.Tree.level",
    "تريليب_تري_تري_لينك_باست_نود": "treelib.tree.Tree.link_past_node",
    "تريليب_تري_تري_موف_نود": "treelib.tree.Tree.move_node",
    "تريليب_تري_تري_ميرج": "treelib.tree.Tree.merge",
    "تريليب_تري_تري_هل_انسيستور": "treelib.tree.Tree.is_ancestor",
    "تريليب_تري_تري_هل_برانتش": "treelib.tree.Tree.is_branch",
    "تريليب_تري_تري_يحتوي": "treelib.tree.Tree.contains",
    "تريليب_تري_تري_يكسباند_تري": "treelib.tree.Tree.expand_tree",
    "تريليب_ميسك_ديبريكاتيد": "treelib.misc.deprecated",
    "تريليب_نود_نود": "treelib.node.Node",
    "تريليب_نود_نود_بريديسيسور": "treelib.node.Node.predecessor",
    "تريليب_نود_نود_حدّث_بوينتير": "treelib.node.Node.update_bpointer",
    "تريليب_نود_نود_حدّث_سوكسيسورس": "treelib.node.Node.update_successors",
    "تريليب_نود_نود_حدّث_فبوينتير": "treelib.node.Node.update_fpointer",
    "تريليب_نود_نود_ريسيت_بوينتيرس": "treelib.node.Node.reset_pointers",
    "تريليب_نود_نود_سوكسيسورس": "treelib.node.Node.successors",
    "تريليب_نود_نود_ضبط_بريديسيسور": "treelib.node.Node.set_predecessor",
    "تريليب_نود_نود_ضبط_سوكسيسورس": "treelib.node.Node.set_successors",
    "تريليب_نود_نود_ضبط_ينيتيال_تري_يد": "treelib.node.Node.set_initial_tree_id",
    "تريليب_نود_نود_كلون_بوينتيرس": "treelib.node.Node.clone_pointers",
    "تريليب_نود_نود_هل_روت": "treelib.node.Node.is_root",
    "تريليب_نود_نود_هل_ليف": "treelib.node.Node.is_leaf",
    "تريليب_يكسيبتيونس_دوبليكاتيد_نود_يد_خطأ": "treelib.exceptions.DuplicatedNodeIdError",
    "تريليب_يكسيبتيونس_لوب_خطأ": "treelib.exceptions.LoopError",
    "تريليب_يكسيبتيونس_لينك_باست_روت_نود_خطأ": "treelib.exceptions.LinkPastRootNodeError",
    "تريليب_يكسيبتيونس_مولتيبل_روت_خطأ": "treelib.exceptions.MultipleRootError",
    "تريليب_يكسيبتيونس_نود_ID_ابسينت_خطأ": "treelib.exceptions.NodeIDAbsentError",
    "تريليب_يكسيبتيونس_نود_بروبيرتي_ابسينت_خطأ": "treelib.exceptions.NodePropertyAbsentError",
    "تريليب_يكسيبتيونس_نود_بروبيرتي_خطأ": "treelib.exceptions.NodePropertyError",
    "تريليب_يكسيبتيونس_ينفاليد_ليفيل_رقم": "treelib.exceptions.InvalidLevelNumber",
}

TREELIB_CONSTS = {
    "تريليب_تري_تري_DEPTH": "treelib.tree.Tree.DEPTH",
    "تريليب_تري_تري_ROOT": "treelib.tree.Tree.ROOT",
    "تريليب_تري_تري_WIDTH": "treelib.tree.Tree.WIDTH",
    "تريليب_تري_تري_زيجزاج": "treelib.tree.Tree.ZIGZAG",
    "تريليب_نود_نود_ADD": "treelib.node.Node.ADD",
    "تريليب_نود_نود_أدرج": "treelib.node.Node.INSERT",
    "تريليب_نود_نود_احذف": "treelib.node.Node.DELETE",
    "تريليب_نود_نود_ريبلاك": "treelib.node.Node.REPLACE",
}

IMPORT_MODULES = ['treelib', 'treelib.exceptions', 'treelib.misc', 'treelib.node', 'treelib.tree']
IMPORT_CHECK = r"(?<![\w.])(?:treelib)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TREELIB_HELP = [
    "# treelib - مكتبة treelib للغة APL",
]

_TREELIB_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _treelib_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TREELIB_CONSTS:
        return TREELIB_CONSTS[word]
    if word in TREELIB_FUNCS:
        return TREELIB_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TREELIB_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TREELIB_TOKEN.sub(_treelib_replace, text)
