# clean-arabic

مكتبة بايثون صغيرة وبدون أي اعتماديات لتنظيف النص العربي:
إزالة التشكيل والتطويل، وتوحيد الألف والياء والتاء المربوطة، وتنظيف المسافات.

A tiny, dependency-free Python library for cleaning Arabic text.

## الاستخدام | Usage

```python
from arabic_clean import clean

clean("أَهْلاً   بِكُمْ")          # "اهلا بكم"
clean("مدرسة", taa_marbuta=True)   # "مدرسه"
```

من سطر الأوامر:

```bash
python arabic_clean.py "أَهْلاً بِكُمْ"
```

## الدوال | Functions

| الدالة | الوظيفة |
|---|---|
| `remove_tashkeel` | إزالة التشكيل |
| `remove_tatweel` | إزالة التطويل |
| `normalize_alef` | أ إ آ ← ا |
| `normalize_yaa` | ى ← ي |
| `normalize_taa_marbuta` | ة ← ه |
| `clean` | تنظيف شامل بخيارات |

## الاختبارات | Tests

```bash
pip install pytest
pytest
```

## المساهمة | Contributing

المساهمات مرحب بها! افتح Issue أو Pull Request.

## الرخصة | License

MIT
