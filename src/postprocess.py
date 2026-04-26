import re
from typing import List


STOP_SECTIONS = [
    "Kaynakça",
    "Kaynaklar",
    "Ayrıca bakınız",
    "Dış bağlantılar",
    "Dipnotlar",
    "Notlar",
    "Referanslar",
    "Bibliyografya",
    "Konuyla ilgili yayınlar",
    "İlgili maddeler",
]


def remove_after_stop_sections(text: str) -> str:
    """
    Wikipedia tarzı sayfalarda Kaynakça, Dış bağlantılar gibi
    dataset için gereksiz bölümlerden sonrasını keser.
    """
    if not text:
        return text

    cut_positions = []

    for section in STOP_SECTIONS:
        pattern = rf"\n\s*{re.escape(section)}\s*\n"
        match = re.search(pattern, text, flags=re.IGNORECASE)

        if match:
            cut_positions.append(match.start())

    if cut_positions:
        return text[:min(cut_positions)]

    return text


def clean_sentence(sentence: str) -> str:
    sentence = sentence.strip()

    # Fazla boşlukları temizle
    sentence = re.sub(r"\s+", " ", sentence)

    # Wikipedia referans kalıntıları: [1], [23], [a]
    sentence = re.sub(r"\[[0-9a-zA-Z]+\]", "", sentence)

    # Bozuk boşluk/noktalama
    sentence = sentence.replace(" ,", ",")
    sentence = sentence.replace(" .", ".")
    sentence = sentence.replace(" ;", ";")
    sentence = sentence.replace(" :", ":")
    sentence = sentence.replace("( ", "(")
    sentence = sentence.replace(" )", ")")

    # Tekrar boşluk temizliği
    sentence = re.sub(r"\s+", " ", sentence).strip()

    return sentence


def postprocess_sentences(sentences: List[str]) -> List[str]:
    cleaned_sentences = []

    seen = set()

    for sentence in sentences:
        cleaned = clean_sentence(sentence)

        if not cleaned:
            continue

        # Aynı run içinde duplicate engeli
        normalized = cleaned.lower()

        if normalized in seen:
            continue

        seen.add(normalized)
        cleaned_sentences.append(cleaned)

    return cleaned_sentences