import re
from typing import List


STOP_SECTIONS = [
    "Kaynakca",
    "Kaynaklar",
    "Ayrica bakiniz",
    "Dis baglantilar",
    "Dipnotlar",
    "Notlar",
    "Referanslar",
    "Bibliyografya",
    "Konuyla ilgili yayinlar",
    "Ilgili maddeler",
    "Kaynakça",
    "Ayrıca bakınız",
    "Dış bağlantılar",
    "Konuyla ilgili yayınlar",
    "İlgili maddeler",
]


def remove_after_stop_sections(text: str) -> str:
    """
    Wikipedia tarzi sayfalarda Kaynakca, Dis baglantilar gibi
    dataset icin gereksiz bolumlerden sonrasini keser.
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

    sentence = re.sub(r"\s+", " ", sentence)
    sentence = re.sub(r"\[[0-9a-zA-Z]+\]", "", sentence)
    sentence = re.sub(r"\s+", " ", sentence)

    sentence = sentence.replace(" ,", ",")
    sentence = sentence.replace(" .", ".")
    sentence = sentence.replace(" ;", ";")
    sentence = sentence.replace(" :", ":")
    sentence = sentence.replace("( ", "(")
    sentence = sentence.replace(" )", ")")

    return re.sub(r"\s+", " ", sentence).strip()


def postprocess_sentences(sentences: List[str]) -> List[str]:
    cleaned_sentences = []
    seen = set()

    for sentence in sentences:
        cleaned = clean_sentence(sentence)

        if not cleaned:
            continue

        normalized = cleaned.lower()

        if normalized in seen:
            continue

        seen.add(normalized)
        cleaned_sentences.append(cleaned)

    return cleaned_sentences
