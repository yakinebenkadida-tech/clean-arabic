"""arabic-clean: أدوات بسيطة لتنظيف النص العربي."""

import re

__version__ = "0.1.0"

_TASHKEEL = re.compile(r"[\u064B-\u0652\u0670]")
_TATWEEL = "\u0640"
_ALEF_VARIANTS = re.compile(r"[\u0622\u0623\u0625]")
_EXTRA_SPACES = re.compile(r"\s+")


def remove_tashkeel(text: str) -> str:
    """إزالة التشكيل (الفتحة والضمة والكسرة والسكون...)."""
    return _TASHKEEL.sub("", text)


def remove_tatweel(text: str) -> str:
    """إزالة التطويل (ـ)."""
    return text.replace(_TATWEEL, "")


def normalize_alef(text: str) -> str:
    """توحيد الهمزات على الألف: أ إ آ -> ا"""
    return _ALEF_VARIANTS.sub("\u0627", text)


def normalize_yaa(text: str) -> str:
    """توحيد الألف المقصورة: ى -> ي"""
    return text.replace("\u0649", "\u064A")


def normalize_taa_marbuta(text: str) -> str:
    """تحويل التاء المربوطة إلى هاء: ة -> ه"""
    return text.replace("\u0629", "\u0647")


def clean(
    text: str,
    tashkeel: bool = True,
    tatweel: bool = True,
    alef: bool = True,
    yaa: bool = False,
    taa_marbuta: bool = False,
) -> str:
    """تنظيف شامل للنص حسب الخيارات المطلوبة."""
    if tashkeel:
        text = remove_tashkeel(text)
    if tatweel:
        text = remove_tatweel(text)
    if alef:
        text = normalize_alef(text)
    if yaa:
        text = normalize_yaa(text)
    if taa_marbuta:
        text = normalize_taa_marbuta(text)
    return _EXTRA_SPACES.sub(" ", text).strip()


if __name__ == "__main__":
    import sys

    print(clean(" ".join(sys.argv[1:])))
