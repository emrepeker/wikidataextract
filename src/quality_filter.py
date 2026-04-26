import re
from typing import List


BAD_PATTERNS = [
    r"kaynağından arşivlendi",
    r"erişim tarihi",
    r"wayback machine",
    r"tam metin",
    r"\-\s*\^",
    r"doi:",
    r"ISBN",
    r"ISSN",
    r"cilt:",
    r"sayı:",
    r"sayfa",
    r"erişilmiştir",
    r"uzmanlık tezi",
    r"prospektif bir analiz",
     r"state library",
    r"library of",
    r"dergisi",
    r"journal",
    r"press",
    r"publisher"
]


def is_good_sentence(sentence: str) -> bool:
    sentence = sentence.strip()
    # İngilizce / Türkçe gibi etiket içeren kısa cümleleri at
    if "(" in sentence and ")" in sentence and len(sentence.split()) < 8:
        return False
    if sentence.startswith('"') or sentence.startswith("“"):
        return False
    if len(sentence.split()) <= 6 and not any(ch.isdigit() for ch in sentence):
        uppercase_ratio = sum(1 for c in sentence if c.isupper()) / max(len(sentence), 1)

        if uppercase_ratio > 0.2:
            return False
    if len(sentence) < 25:
        return False

    if len(sentence.split()) < 4:
        return False

    if sentence[0].islower():
        return False

    if not re.search(r"[.!?…]$", sentence):
        return False

    lower_sentence = sentence.lower()

    for pattern in BAD_PATTERNS:
        if re.search(pattern, lower_sentence, flags=re.IGNORECASE):
            return False

    return True


def filter_good_sentences(sentences: List[str]) -> List[str]:
    return [s for s in sentences if is_good_sentence(s)]