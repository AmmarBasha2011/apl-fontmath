"""مولّد تلقائياً — مكتبة fontmath لـ APL.

مكتبة fontMath للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية fontMath، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FONTMATH_FUNCS = {
    "فونت_ماث_ماث_ترانسفورم_شالو_ترانسفورم": "fontMath.mathTransform.ShallowTransform",
    "فونت_ماث_ماث_ترانسفورم_شالو_ترانسفورم_اس_صف": "fontMath.mathTransform.ShallowTransform.asTuple",
    "فونت_ماث_ماث_ترانسفورم_فونت_ماث_وارنينج": "fontMath.mathTransform.FontMathWarning",
    "فونت_ماث_ماث_ترانسفورم_ماتريكس_إلى_ماث_ترانسفورم": "fontMath.mathTransform.matrixToMathTransform",
    "فونت_ماث_ماث_ترانسفورم_ماث_ترانسفورم": "fontMath.mathTransform.MathTransform",
    "فونت_ماث_ماث_ترانسفورم_ماث_ترانسفورم_إلى_ماتريكس": "fontMath.mathTransform.mathTransformToMatrix",
    "فونت_ماث_ماث_ترانسفورم_ماث_ترانسفورم_اعكس_ترانسفورم": "fontMath.mathTransform.MathTransform.reverseTransform",
    "فونت_ماث_ماث_ترانسفورم_ماث_ترانسفورم_انسخ": "fontMath.mathTransform.MathTransform.copy",
    "فونت_ماث_ماث_ترانسفورم_ماث_ترانسفورم_بدّل": "fontMath.mathTransform.MathTransform.transpose",
    "فونت_ماث_ماث_ترانسفورم_ماث_ترانسفورم_ترانسفورم": "fontMath.mathTransform.MathTransform.transform",
    "فونت_ماث_ماث_ترانسفورم_ماث_ترانسفورم_ترانسلات": "fontMath.mathTransform.MathTransform.translate",
    "فونت_ماث_ماث_ترانسفورم_ماث_ترانسفورم_دوّر": "fontMath.mathTransform.MathTransform.rotate",
    "فونت_ماث_ماث_ترانسفورم_ماث_ترانسفورم_دوّر_ديجريس": "fontMath.mathTransform.MathTransform.rotateDegrees",
    "فونت_ماث_ماث_ترانسفورم_ماث_ترانسفورم_ديكومبوس": "fontMath.mathTransform.MathTransform.decompose",
    "فونت_ماث_ماث_ترانسفورم_ماث_ترانسفورم_سكال": "fontMath.mathTransform.MathTransform.scale",
    "فونت_ماث_ماث_ترانسفورم_ماث_ترانسفورم_سكال_سيجن": "fontMath.mathTransform.MathTransform.scaleSign",
    "فونت_ماث_ماث_ترانسفورم_ماث_ترانسفورم_سكيو": "fontMath.mathTransform.MathTransform.skew",
    "فونت_ماث_ماث_ترانسفورم_ماث_ترانسفورم_سكيو_ديجريس": "fontMath.mathTransform.MathTransform.skewDegrees",
    "فونت_ماث_ماث_ترانسفورم_ماث_ترانسفورم_كالك_فروم_قيم": "fontMath.mathTransform.MathTransform.calcFromValues",
    "فونت_ماث_ماث_ترانسفورم_ماث_ترانسفورم_كومبوس": "fontMath.mathTransform.MathTransform.compose",
    "فونت_ماث_ماث_ترانسفورم_ماث_ترانسفورم_يق": "fontMath.mathTransform.MathTransform.eq",
    "فونت_ماث_ماث_ترانسفورم_ماث_ترانسفورم_ينتيربولات": "fontMath.mathTransform.MathTransform.interpolate",
    "فونت_ماث_ماث_ترانسفورم_ماث_ترانسفورم_ينفيرس": "fontMath.mathTransform.MathTransform.inverse",
    "فونت_ماث_ماث_جليف_صفّي_ريدوندانت_بوينت_بين": "fontMath.mathGlyph.FilterRedundantPointPen",
    "فونت_ماث_ماث_جليف_صفّي_ريدوندانت_بوينت_بين_أضف_بوينت": "fontMath.mathGlyph.FilterRedundantPointPen.addPoint",
    "فونت_ماث_ماث_جليف_صفّي_ريدوندانت_بوينت_بين_أضف_كومبونينت": "fontMath.mathGlyph.FilterRedundantPointPen.addComponent",
    "فونت_ماث_ماث_جليف_صفّي_ريدوندانت_بوينت_بين_بداية_مسار": "fontMath.mathGlyph.FilterRedundantPointPen.beginPath",
    "فونت_ماث_ماث_جليف_صفّي_ريدوندانت_بوينت_بين_نهاية_مسار": "fontMath.mathGlyph.FilterRedundantPointPen.endPath",
    "فونت_ماث_ماث_جليف_ماث_جليف": "fontMath.mathGlyph.MathGlyph",
    "فونت_ماث_ماث_جليف_ماث_جليف_انسخ": "fontMath.mathGlyph.MathGlyph.copy",
    "فونت_ماث_ماث_جليف_ماث_جليف_انسخ_ويثاوت_ماث_سوب_وبجيكتس": "fontMath.mathGlyph.MathGlyph.copyWithoutMathSubObjects",
    "فونت_ماث_ماث_جليف_ماث_جليف_بين": "fontMath.mathGlyph.MathGlyphPen",
    "فونت_ماث_ماث_جليف_ماث_جليف_بين_أضف_بوينت": "fontMath.mathGlyph.MathGlyphPen.addPoint",
    "فونت_ماث_ماث_جليف_ماث_جليف_بين_أضف_كومبونينت": "fontMath.mathGlyph.MathGlyphPen.addComponent",
    "فونت_ماث_ماث_جليف_ماث_جليف_بين_بداية_مسار": "fontMath.mathGlyph.MathGlyphPen.beginPath",
    "فونت_ماث_ماث_جليف_ماث_جليف_بين_نهاية_مسار": "fontMath.mathGlyph.MathGlyphPen.endPath",
    "فونت_ماث_ماث_جليف_ماث_جليف_جلب_بوينت_بين": "fontMath.mathGlyph.MathGlyph.getPointPen",
    "فونت_ماث_ماث_جليف_ماث_جليف_دراو": "fontMath.mathGlyph.MathGlyph.draw",
    "فونت_ماث_ماث_جليف_ماث_جليف_دراو_بوينتس": "fontMath.mathGlyph.MathGlyph.drawPoints",
    "فونت_ماث_ماث_جليف_ماث_جليف_راوند": "fontMath.mathGlyph.MathGlyph.round",
    "فونت_ماث_ماث_جليف_ماث_جليف_يكستراكت_جليف": "fontMath.mathGlyph.MathGlyph.extractGlyph",
    "فونت_ماث_ماث_فونكتيونس_أضف": "fontMath.mathFunctions.add",
    "فونت_ماث_ماث_فونكتيونس_أضف_بت": "fontMath.mathFunctions.addPt",
    "فونت_ماث_ماث_فونكتيونس_ديف": "fontMath.mathFunctions.div",
    "فونت_ماث_ماث_فونكتيونس_ديف_بت": "fontMath.mathFunctions.divPt",
    "فونت_ماث_ماث_فونكتيونس_راوند_2": "fontMath.mathFunctions.round2",
    "فونت_ماث_ماث_فونكتيونس_سوب": "fontMath.mathFunctions.sub",
    "فونت_ماث_ماث_فونكتيونس_سوب_بت": "fontMath.mathFunctions.subPt",
    "فونت_ماث_ماث_فونكتيونس_ضبط_راوند_عشري_فونكتيون": "fontMath.mathFunctions.setRoundFloatFunction",
    "فونت_ماث_ماث_فونكتيونس_ضبط_راوند_ينتيجير_فونكتيون": "fontMath.mathFunctions.setRoundIntegerFunction",
    "فونت_ماث_ماث_فونكتيونس_عامل_انجل": "fontMath.mathFunctions.factorAngle",
    "فونت_ماث_ماث_فونكتيونس_مول": "fontMath.mathFunctions.mul",
    "فونت_ماث_ماث_فونكتيونس_مول_بت": "fontMath.mathFunctions.mulPt",
    "فونت_ماث_ماث_كيرنينج_ماث_كيرنينج": "fontMath.mathKerning.MathKerning",
    "فونت_ماث_ماث_كيرنينج_ماث_كيرنينج_أضف_إلى": "fontMath.mathKerning.MathKerning.addTo",
    "فونت_ماث_ماث_كيرنينج_ماث_كيرنينج_انسخ": "fontMath.mathKerning.MathKerning.copy",
    "فونت_ماث_ماث_كيرنينج_ماث_كيرنينج_جراوبس": "fontMath.mathKerning.MathKerning.groups",
    "فونت_ماث_ماث_كيرنينج_ماث_كيرنينج_جلب": "fontMath.mathKerning.MathKerning.get",
    "فونت_ماث_ماث_كيرنينج_ماث_كيرنينج_جويس_زوج_نوع": "fontMath.mathKerning.MathKerning.guessPairType",
    "فونت_ماث_ماث_كيرنينج_ماث_كيرنينج_حدّث": "fontMath.mathKerning.MathKerning.update",
    "فونت_ماث_ماث_كيرنينج_ماث_كيرنينج_حدّث_جراوبس": "fontMath.mathKerning.MathKerning.updateGroups",
    "فونت_ماث_ماث_كيرنينج_ماث_كيرنينج_راوند": "fontMath.mathKerning.MathKerning.round",
    "فونت_ماث_ماث_كيرنينج_ماث_كيرنينج_عناصر": "fontMath.mathKerning.MathKerning.items",
    "فونت_ماث_ماث_كيرنينج_ماث_كيرنينج_قيم": "fontMath.mathKerning.MathKerning.values",
    "فونت_ماث_ماث_كيرنينج_ماث_كيرنينج_كلينوب": "fontMath.mathKerning.MathKerning.cleanup",
    "فونت_ماث_ماث_كيرنينج_ماث_كيرنينج_مفاتيح": "fontMath.mathKerning.MathKerning.keys",
    "فونت_ماث_ماث_كيرنينج_ماث_كيرنينج_يكستراكت_كيرنينج": "fontMath.mathKerning.MathKerning.extractKerning",
    "فونت_ماث_ماث_معلومات_ماث_معلومات": "fontMath.mathInfo.MathInfo",
    "فونت_ماث_ماث_معلومات_ماث_معلومات_انسخ": "fontMath.mathInfo.MathInfo.copy",
    "فونت_ماث_ماث_معلومات_ماث_معلومات_راوند": "fontMath.mathInfo.MathInfo.round",
    "فونت_ماث_ماث_معلومات_ماث_معلومات_يكستراكت_معلومات": "fontMath.mathInfo.MathInfo.extractInfo",
}

FONTMATH_CONSTS = {
}

IMPORT_MODULES = ['fontMath', 'fontMath.mathFunctions', 'fontMath.mathGlyph', 'fontMath.mathInfo', 'fontMath.mathKerning', 'fontMath.mathTransform']
IMPORT_CHECK = r"(?<![\w.])(?:fontMath)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FONTMATH_HELP = [
    "# fontmath - مكتبة fontMath للغة APL",
]

_FONTMATH_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _fontmath_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FONTMATH_CONSTS:
        return FONTMATH_CONSTS[word]
    if word in FONTMATH_FUNCS:
        return FONTMATH_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FONTMATH_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FONTMATH_TOKEN.sub(_fontmath_replace, text)
