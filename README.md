# مكتبة fontmath للغة APL

مكتبة fontMath للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `fontMath`.

## التثبيت

```
عمار مكتبة تحميل fontmath
```

أو من داخل مشروعك:

```apl
استورد fontMath
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `fontMath`، فلازم تكون متسطبة:

```
pip install fontMath
```

## الكلمات اللي بتضيفها

**71 عنصراً عربياً** (الدوال: 71، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `فونت_ماث_ماث_ترانسفورم_شالو_ترانسفورم` | `fontMath.mathTransform.ShallowTransform` | دالة |
| `فونت_ماث_ماث_ترانسفورم_شالو_ترانسفورم_اس_صف` | `fontMath.mathTransform.ShallowTransform.asTuple` | دالة |
| `فونت_ماث_ماث_ترانسفورم_فونت_ماث_وارنينج` | `fontMath.mathTransform.FontMathWarning` | دالة |
| `فونت_ماث_ماث_ترانسفورم_ماتريكس_إلى_ماث_ترانسفورم` | `fontMath.mathTransform.matrixToMathTransform` | دالة |
| `فونت_ماث_ماث_ترانسفورم_ماث_ترانسفورم` | `fontMath.mathTransform.MathTransform` | دالة |
| `فونت_ماث_ماث_ترانسفورم_ماث_ترانسفورم_إلى_ماتريكس` | `fontMath.mathTransform.mathTransformToMatrix` | دالة |
| `فونت_ماث_ماث_ترانسفورم_ماث_ترانسفورم_اعكس_ترانسفورم` | `fontMath.mathTransform.MathTransform.reverseTransform` | دالة |
| `فونت_ماث_ماث_ترانسفورم_ماث_ترانسفورم_انسخ` | `fontMath.mathTransform.MathTransform.copy` | دالة |
| `فونت_ماث_ماث_ترانسفورم_ماث_ترانسفورم_بدّل` | `fontMath.mathTransform.MathTransform.transpose` | دالة |
| `فونت_ماث_ماث_ترانسفورم_ماث_ترانسفورم_ترانسفورم` | `fontMath.mathTransform.MathTransform.transform` | دالة |
| `فونت_ماث_ماث_ترانسفورم_ماث_ترانسفورم_ترانسلات` | `fontMath.mathTransform.MathTransform.translate` | دالة |
| `فونت_ماث_ماث_ترانسفورم_ماث_ترانسفورم_دوّر` | `fontMath.mathTransform.MathTransform.rotate` | دالة |
| `فونت_ماث_ماث_ترانسفورم_ماث_ترانسفورم_دوّر_ديجريس` | `fontMath.mathTransform.MathTransform.rotateDegrees` | دالة |
| `فونت_ماث_ماث_ترانسفورم_ماث_ترانسفورم_ديكومبوس` | `fontMath.mathTransform.MathTransform.decompose` | دالة |
| `فونت_ماث_ماث_ترانسفورم_ماث_ترانسفورم_سكال` | `fontMath.mathTransform.MathTransform.scale` | دالة |
| `فونت_ماث_ماث_ترانسفورم_ماث_ترانسفورم_سكال_سيجن` | `fontMath.mathTransform.MathTransform.scaleSign` | دالة |
| `فونت_ماث_ماث_ترانسفورم_ماث_ترانسفورم_سكيو` | `fontMath.mathTransform.MathTransform.skew` | دالة |
| `فونت_ماث_ماث_ترانسفورم_ماث_ترانسفورم_سكيو_ديجريس` | `fontMath.mathTransform.MathTransform.skewDegrees` | دالة |
| `فونت_ماث_ماث_ترانسفورم_ماث_ترانسفورم_كالك_فروم_قيم` | `fontMath.mathTransform.MathTransform.calcFromValues` | دالة |
| `فونت_ماث_ماث_ترانسفورم_ماث_ترانسفورم_كومبوس` | `fontMath.mathTransform.MathTransform.compose` | دالة |
| `فونت_ماث_ماث_ترانسفورم_ماث_ترانسفورم_يق` | `fontMath.mathTransform.MathTransform.eq` | دالة |
| `فونت_ماث_ماث_ترانسفورم_ماث_ترانسفورم_ينتيربولات` | `fontMath.mathTransform.MathTransform.interpolate` | دالة |
| `فونت_ماث_ماث_ترانسفورم_ماث_ترانسفورم_ينفيرس` | `fontMath.mathTransform.MathTransform.inverse` | دالة |
| `فونت_ماث_ماث_جليف_صفّي_ريدوندانت_بوينت_بين` | `fontMath.mathGlyph.FilterRedundantPointPen` | دالة |
| `فونت_ماث_ماث_جليف_صفّي_ريدوندانت_بوينت_بين_أضف_بوينت` | `fontMath.mathGlyph.FilterRedundantPointPen.addPoint` | دالة |
| `فونت_ماث_ماث_جليف_صفّي_ريدوندانت_بوينت_بين_أضف_كومبونينت` | `fontMath.mathGlyph.FilterRedundantPointPen.addComponent` | دالة |
| `فونت_ماث_ماث_جليف_صفّي_ريدوندانت_بوينت_بين_بداية_مسار` | `fontMath.mathGlyph.FilterRedundantPointPen.beginPath` | دالة |
| `فونت_ماث_ماث_جليف_صفّي_ريدوندانت_بوينت_بين_نهاية_مسار` | `fontMath.mathGlyph.FilterRedundantPointPen.endPath` | دالة |
| `فونت_ماث_ماث_جليف_ماث_جليف` | `fontMath.mathGlyph.MathGlyph` | دالة |
| `فونت_ماث_ماث_جليف_ماث_جليف_انسخ` | `fontMath.mathGlyph.MathGlyph.copy` | دالة |
| `فونت_ماث_ماث_جليف_ماث_جليف_انسخ_ويثاوت_ماث_سوب_وبجيكتس` | `fontMath.mathGlyph.MathGlyph.copyWithoutMathSubObjects` | دالة |
| `فونت_ماث_ماث_جليف_ماث_جليف_بين` | `fontMath.mathGlyph.MathGlyphPen` | دالة |
| `فونت_ماث_ماث_جليف_ماث_جليف_بين_أضف_بوينت` | `fontMath.mathGlyph.MathGlyphPen.addPoint` | دالة |
| `فونت_ماث_ماث_جليف_ماث_جليف_بين_أضف_كومبونينت` | `fontMath.mathGlyph.MathGlyphPen.addComponent` | دالة |
| `فونت_ماث_ماث_جليف_ماث_جليف_بين_بداية_مسار` | `fontMath.mathGlyph.MathGlyphPen.beginPath` | دالة |
| `فونت_ماث_ماث_جليف_ماث_جليف_بين_نهاية_مسار` | `fontMath.mathGlyph.MathGlyphPen.endPath` | دالة |
| `فونت_ماث_ماث_جليف_ماث_جليف_جلب_بوينت_بين` | `fontMath.mathGlyph.MathGlyph.getPointPen` | دالة |
| `فونت_ماث_ماث_جليف_ماث_جليف_دراو` | `fontMath.mathGlyph.MathGlyph.draw` | دالة |
| `فونت_ماث_ماث_جليف_ماث_جليف_دراو_بوينتس` | `fontMath.mathGlyph.MathGlyph.drawPoints` | دالة |
| `فونت_ماث_ماث_جليف_ماث_جليف_راوند` | `fontMath.mathGlyph.MathGlyph.round` | دالة |
| `فونت_ماث_ماث_جليف_ماث_جليف_يكستراكت_جليف` | `fontMath.mathGlyph.MathGlyph.extractGlyph` | دالة |
| `فونت_ماث_ماث_فونكتيونس_أضف` | `fontMath.mathFunctions.add` | دالة |
| `فونت_ماث_ماث_فونكتيونس_أضف_بت` | `fontMath.mathFunctions.addPt` | دالة |
| `فونت_ماث_ماث_فونكتيونس_ديف` | `fontMath.mathFunctions.div` | دالة |
| `فونت_ماث_ماث_فونكتيونس_ديف_بت` | `fontMath.mathFunctions.divPt` | دالة |
| `فونت_ماث_ماث_فونكتيونس_راوند_2` | `fontMath.mathFunctions.round2` | دالة |
| `فونت_ماث_ماث_فونكتيونس_سوب` | `fontMath.mathFunctions.sub` | دالة |
| `فونت_ماث_ماث_فونكتيونس_سوب_بت` | `fontMath.mathFunctions.subPt` | دالة |
| `فونت_ماث_ماث_فونكتيونس_ضبط_راوند_عشري_فونكتيون` | `fontMath.mathFunctions.setRoundFloatFunction` | دالة |
| `فونت_ماث_ماث_فونكتيونس_ضبط_راوند_ينتيجير_فونكتيون` | `fontMath.mathFunctions.setRoundIntegerFunction` | دالة |
| `فونت_ماث_ماث_فونكتيونس_عامل_انجل` | `fontMath.mathFunctions.factorAngle` | دالة |
| `فونت_ماث_ماث_فونكتيونس_مول` | `fontMath.mathFunctions.mul` | دالة |
| `فونت_ماث_ماث_فونكتيونس_مول_بت` | `fontMath.mathFunctions.mulPt` | دالة |
| `فونت_ماث_ماث_كيرنينج_ماث_كيرنينج` | `fontMath.mathKerning.MathKerning` | دالة |
| `فونت_ماث_ماث_كيرنينج_ماث_كيرنينج_أضف_إلى` | `fontMath.mathKerning.MathKerning.addTo` | دالة |
| `فونت_ماث_ماث_كيرنينج_ماث_كيرنينج_انسخ` | `fontMath.mathKerning.MathKerning.copy` | دالة |
| `فونت_ماث_ماث_كيرنينج_ماث_كيرنينج_جراوبس` | `fontMath.mathKerning.MathKerning.groups` | دالة |
| `فونت_ماث_ماث_كيرنينج_ماث_كيرنينج_جلب` | `fontMath.mathKerning.MathKerning.get` | دالة |
| `فونت_ماث_ماث_كيرنينج_ماث_كيرنينج_جويس_زوج_نوع` | `fontMath.mathKerning.MathKerning.guessPairType` | دالة |
| `فونت_ماث_ماث_كيرنينج_ماث_كيرنينج_حدّث` | `fontMath.mathKerning.MathKerning.update` | دالة |
| `فونت_ماث_ماث_كيرنينج_ماث_كيرنينج_حدّث_جراوبس` | `fontMath.mathKerning.MathKerning.updateGroups` | دالة |
| `فونت_ماث_ماث_كيرنينج_ماث_كيرنينج_راوند` | `fontMath.mathKerning.MathKerning.round` | دالة |
| `فونت_ماث_ماث_كيرنينج_ماث_كيرنينج_عناصر` | `fontMath.mathKerning.MathKerning.items` | دالة |
| `فونت_ماث_ماث_كيرنينج_ماث_كيرنينج_قيم` | `fontMath.mathKerning.MathKerning.values` | دالة |
| `فونت_ماث_ماث_كيرنينج_ماث_كيرنينج_كلينوب` | `fontMath.mathKerning.MathKerning.cleanup` | دالة |
| `فونت_ماث_ماث_كيرنينج_ماث_كيرنينج_مفاتيح` | `fontMath.mathKerning.MathKerning.keys` | دالة |
| `فونت_ماث_ماث_كيرنينج_ماث_كيرنينج_يكستراكت_كيرنينج` | `fontMath.mathKerning.MathKerning.extractKerning` | دالة |
| `فونت_ماث_ماث_معلومات_ماث_معلومات` | `fontMath.mathInfo.MathInfo` | دالة |
| `فونت_ماث_ماث_معلومات_ماث_معلومات_انسخ` | `fontMath.mathInfo.MathInfo.copy` | دالة |
| `فونت_ماث_ماث_معلومات_ماث_معلومات_راوند` | `fontMath.mathInfo.MathInfo.round` | دالة |
| `فونت_ماث_ماث_معلومات_ماث_معلومات_يكستراكت_معلومات` | `fontMath.mathInfo.MathInfo.extractInfo` | دالة |
