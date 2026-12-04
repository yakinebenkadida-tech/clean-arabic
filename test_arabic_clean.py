from arabic_clean import (
    clean,
    normalize_alef,
    normalize_taa_marbuta,
    normalize_yaa,
    remove_tashkeel,
    remove_tatweel,
)


def test_remove_tashkeel():
    assert remove_tashkeel("مُحَمَّدٌ") == "محمد"


def test_remove_tatweel():
    assert remove_tatweel("العـــربية") == "العربية"


def test_normalize_alef():
    assert normalize_alef("أحمد إبراهيم آمن") == "احمد ابراهيم امن"


def test_normalize_yaa():
    assert normalize_yaa("على") == "علي"


def test_normalize_taa_marbuta():
    assert normalize_taa_marbuta("مدرسة") == "مدرسه"


def test_clean_default():
    assert clean("  أَهْلاً   بِكُمْ  ") == "اهلا بكم"
