"""مولّد تلقائياً — مكتبة ipytree لـ APL.

مكتبة ipytree للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ipytree، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

IPYTREE_FUNCS = {
    "يبيتري_تري_تري": "ipytree.tree.Tree",
    "يبيتري_تري_تري_أضف_نود": "ipytree.tree.Tree.add_node",
    "يبيتري_تري_تري_احذف_نود": "ipytree.tree.Tree.remove_node",
    "يبيتري_تري_نود": "ipytree.tree.Node",
    "يبيتري_تري_نود_أضف_نود": "ipytree.tree.Node.add_node",
    "يبيتري_تري_نود_احذف_نود": "ipytree.tree.Node.remove_node",
    "يبيتري_تري_يد_جين": "ipytree.tree.id_gen",
}

IPYTREE_CONSTS = {
}

IMPORT_MODULES = ['ipytree', 'ipytree.tree']
IMPORT_CHECK = r"(?<![\w.])(?:ipytree)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

IPYTREE_HELP = [
    "# ipytree - مكتبة ipytree للغة APL",
]

_IPYTREE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _ipytree_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in IPYTREE_CONSTS:
        return IPYTREE_CONSTS[word]
    if word in IPYTREE_FUNCS:
        return IPYTREE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def IPYTREE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _IPYTREE_TOKEN.sub(_ipytree_replace, text)
