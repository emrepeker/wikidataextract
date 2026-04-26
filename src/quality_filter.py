import re
from typing import List


TURKISH_CHARS = set("çğıöşüÇĞİÖŞÜ")

TURKISH_COMMON_WORDS = {
    "ve", "veya", "ile", "bir", "bu", "şu", "için", "olarak",
    "olan", "de", "da", "ise", "daha", "çok", "gibi", "sonra",
    "ancak", "fakat", "çünkü", "kadar", "tarafından", "üzerine",
    "göre", "vardır", "olmuştur", "edilmiştir", "olarak",
    "bulunur", "bulunmaktadır", "yapılır", "kullanılır"
}

ENGLISH_REFERENCE_WORDS = {
    "the", "and", "from", "under", "with", "between", "of",
    "in", "on", "for", "to", "by", "press", "university",
    "history", "rule", "china", "europe", "lower", "cambrian",
    "journal", "proceedings", "available", "retrieved", "official"
}


def has_turkish_char(sentence: str) -> bool:
    return any(ch in TURKISH_CHARS for ch in sentence)


def has_turkish_common_word(sentence: str) -> bool:
    words = re.findall(r"\b\w+\b", sentence.lower())
    return any(word in TURKISH_COMMON_WORDS for word in words)


def looks_like_english_reference(sentence: str) -> bool:
    words = re.findall(r"[A-Za-z]+", sentence.lower())

    if not words:
        return False

    english_count = sum(1 for word in words if word in ENGLISH_REFERENCE_WORDS)

    if english_count >= 2 and not has_turkish_char(sentence) and not has_turkish_common_word(sentence):
        return True

    return False


def has_unbalanced_parentheses(sentence: str) -> bool:
    return sentence.count("(") != sentence.count(")")


def looks_like_reference_or_metadata(sentence: str) -> bool:
    lowered = sentence.lower()

    bad_patterns = [
        r"\(pdf",
        r"http",
        r"www\.",
        r"doi",
        r"isbn",
        r"archive",
        r"retrieved",
        r"erişim tarihi",
        r"tarihinde erişildi",
        r"kaynakça",
        r"kaynaklar",
        r"dış bağlantılar",
        r"ayrıca bakınız",
        r"dipnotlar",
        r"notlar",
        r"bibliyografya",
        r"wayback machine",
        r"kaynağından arşivlendi",
        r"tarihinde kaynağından",
        r"transcript available",
        r"pbs\.org",
        r"youtube",
        r"web sitesi",
        r"resm[iî] web sitesi",
        r"official website",
        r"proceedings of",
        r"university press",
        r"journal",
        r"yale üniversitesi",
        r"kaliforniya üniversitesi",
        r"türk tarih kurumu yayınları",
        r"kültür bakanlığı",
        r"yayınları",
        r"dergisi",
        r"ansiklopedisi",
        r"^\(\)\s*[-–—]\s*\^",
    ]

    for pattern in bad_patterns:
        if re.search(pattern, lowered):
            return True

    if sentence.startswith(("-", "•", "*")):
        return True

    if "^" in sentence:
        return True

    if "(ingilizce)" in lowered:
        return True

    if re.search(r"^(istanbul|ankara|berkeley|cambridge|oxford|new york|london|new haven|eskişehir):", lowered):
        return True

    years = re.findall(r"\b\d{4}\b", sentence)
    if len(years) >= 2 and len(sentence.split()) < 14:
        return True

    if '"' in sentence and looks_like_english_reference(sentence):
        return True

    if "←" in sentence:
        return True

    if re.search(r"\badım\s+\d+", lowered):
        return True

    return False


def has_too_many_symbols(sentence: str) -> bool:
    symbol_count = len(
        re.findall(r"[^a-zA-ZçğıöşüÇĞİÖŞÜ0-9\s.,;:!?()\-']", sentence)
    )
    return symbol_count >= 4


def has_bad_numeric_ratio(sentence: str) -> bool:
    digit_ratio = sum(c.isdigit() for c in sentence) / len(sentence)
    return digit_ratio > 0.30


def has_bad_symbol_ratio(sentence: str) -> bool:
    symbol_ratio = sum(
        not c.isalnum() and not c.isspace()
        for c in sentence
    ) / len(sentence)
    return symbol_ratio > 0.30


def is_good_sentence(sentence: str) -> bool:
    sentence = sentence.strip()

    if not sentence:
        return False

    if len(sentence) < 35:
        return False

    if len(sentence) > 300:
        return False

    words = sentence.split()

    if len(words) < 7:
        return False

    if len(words) > 35:
        return False

    if not sentence.endswith((".", "?", "!")):
        return False

    if not sentence[0].isupper():
        return False

    if has_unbalanced_parentheses(sentence):
        return False

    if looks_like_reference_or_metadata(sentence):
        return False

    if looks_like_english_reference(sentence):
        return False

    if not has_turkish_char(sentence) and not has_turkish_common_word(sentence):
        return False

    if has_too_many_symbols(sentence):
        return False

    if has_bad_numeric_ratio(sentence):
        return False

    if has_bad_symbol_ratio(sentence):
        return False

    # 🔥 YENİ EKLENENLER

    # çok İngilizce içerik ama Türkçe yok
    if re.search(r"[A-Za-z]{5,}.*[A-Za-z]{5,}.*[A-Za-z]{5,}", sentence) and not has_turkish_char(sentence):
        return False

    # bozuk virgül
    if ",," in sentence:
        return False

    # akademik başlık formatı (Title: Something)
    if re.search(r"\b[A-Za-z]+:\s+[A-Z]", sentence):
        return False

    # tarihle başlayan kaynak cümlesi
    if re.match(r"^\(?\d{1,2}\s+\w+\s+\d{4}\)?", sentence.lower()) and len(words) < 12:
        return False

    # öznesiz kısa tarih cümlesi
    if re.match(r"^\d{3,4}'?te|^\d{3,4}'?de", sentence.lower()) and len(words) < 9:
        return False
    if sentence.lower().startswith(("bknz", "bkz", "bakınız")):
        return False

    if re.search(r"\bsayısı civarında\b", sentence.lower()):
        return False

    if re.search(r"\bile birlikte (i|ı|ii|iii|iv|v|vi|vii|viii|ix|x)\.$", sentence.lower()):
        return False

    return True


def filter_good_sentences(sentences: List[str]) -> List[str]:
    return [sentence for sentence in sentences if is_good_sentence(sentence)]