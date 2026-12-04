"""مولّد تلقائياً — مكتبة triangle لـ APL.

مكتبة triangle للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية triangle، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TRIANGLE_FUNCS = {
    "تريانجل_بيانات_احذف_كومينتس": "triangle.data.remove_comments",
    "تريانجل_بيانات_جلب_بيانات": "triangle.data.get_data",
    "تريانجل_بيانات_جلب_بيانات_دير": "triangle.data.get_data_dir",
    "تريانجل_بيانات_حمّل": "triangle.data.load",
    "تريانجل_بيانات_شو_بيانات": "triangle.data.show_data",
    "تريانجل_بيانات_قسّم": "triangle.data.split",
    "تريانجل_بيانات_لودس": "triangle.data.loads",
    "تريانجل_تري_تريانجولات": "triangle.tri.triangulate",
    "تريانجل_تري_ديلاوني": "triangle.tri.delaunay",
    "تريانجل_تري_فورونوي": "triangle.tri.voronoi",
    "تريانجل_تري_كونفيكس_هول": "triangle.tri.convex_hull",
}

TRIANGLE_CONSTS = {
}

IMPORT_MODULES = ['triangle', 'triangle.data', 'triangle.plot', 'triangle.tri']
IMPORT_CHECK = r"(?<![\w.])(?:triangle)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TRIANGLE_HELP = [
    "# triangle - مكتبة triangle للغة APL",
]

_TRIANGLE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _triangle_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TRIANGLE_CONSTS:
        return TRIANGLE_CONSTS[word]
    if word in TRIANGLE_FUNCS:
        return TRIANGLE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TRIANGLE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TRIANGLE_TOKEN.sub(_triangle_replace, text)
