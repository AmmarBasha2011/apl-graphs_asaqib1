"""مولّد تلقائياً — مكتبة graphs_asaqib1 لـ APL.

مكتبة graphs_asaqib1 للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية graphs_asaqib1، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

GRAPHS_ASAQIB1_FUNCS = {
    "جرافس_اساقيب_1_بفس_بفس": "graphs_asaqib1.bfs.bfs",
    "جرافس_اساقيب_1_سب_ديجكسترا": "graphs_asaqib1.sp.dijkstra",
    "جرافس_اساقيب_1_هيبق_ميرج": "graphs_asaqib1.heapq.merge",
    "جرافس_اساقيب_1_هيبق_نسماليست": "graphs_asaqib1.heapq.nsmallest",
    "جرافس_اساقيب_1_هيبق_نلارجيست": "graphs_asaqib1.heapq.nlargest",
}

GRAPHS_ASAQIB1_CONSTS = {
}

IMPORT_MODULES = ['graphs_asaqib1', 'graphs_asaqib1.bfs', 'graphs_asaqib1.heapq', 'graphs_asaqib1.sp']
IMPORT_CHECK = r"(?<![\w.])(?:graphs_asaqib1)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

GRAPHS_ASAQIB1_HELP = [
    "# graphs_asaqib1 - مكتبة graphs_asaqib1 للغة APL",
]

_GRAPHS_ASAQIB1_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _graphs_asaqib1_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in GRAPHS_ASAQIB1_CONSTS:
        return GRAPHS_ASAQIB1_CONSTS[word]
    if word in GRAPHS_ASAQIB1_FUNCS:
        return GRAPHS_ASAQIB1_FUNCS[word] + (open_paren or "")
    return match.group(0)


def GRAPHS_ASAQIB1_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _GRAPHS_ASAQIB1_TOKEN.sub(_graphs_asaqib1_replace, text)
