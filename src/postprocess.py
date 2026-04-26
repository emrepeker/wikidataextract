import re
from typing import List


STOP_SECTIONS = [
    "Ayrıca bakınız",
    "Kaynakça",
    "Dış bağlantılar",
    "Notlar",
    "Galeri",
    "Bibliyografya",
    "Dipnotlar",
    "Referanslar",
]


def remove_after_stop_sections(text: str) -> str:
    pattern = r"(?i)\b(" + "|".join(map(re.escape, STOP_SECTIONS)) + r")\b"
    match = re.search(pattern, text)

    if match:
        return text[:match.start()].strip()

    return text.strip()


def remove_repeated_heading(sentence: str) -> str:
    sentence = sentence.strip()

    sentence = re.sub(
        r"^(.{3,60}?)\s+\1(?=\s|[,.;:])",
        r"\1",
        sentence,
        flags=re.IGNORECASE
    )

    return sentence.strip()


def clean_sentence(sentence: str) -> str:
    sentence = sentence.strip()

    sentence = re.sub(r"\[\d+\]", "", sentence)
    sentence = re.sub(r"\[\s*\|\s*kaynağı\s*\]", " ", sentence, flags=re.IGNORECASE)

    sentence = sentence.replace("[ kaynağı ]", " ")
    sentence = sentence.replace("[kaynağı]", " ")
    sentence = sentence.replace("kaynağı ]", " ")

    sentence = sentence.replace("değiştir", " ")

    sentence = re.sub(r"^\(\s*", "", sentence)
    sentence = re.sub(r"\s*\)\s*", " ", sentence)

    sentence = re.sub(r"\s+", " ", sentence)

    sentence = remove_repeated_heading(sentence)

    return sentence.strip()


def fix_broken_parentheses(sentences: List[str]) -> List[str]:
    fixed = []
    skip_next = False

    for i in range(len(sentences)):
        if skip_next:
            skip_next = False
            continue

        original = sentences[i].strip()
        s = clean_sentence(original)

        if original.startswith("(") and i + 1 < len(sentences):
            next_s = clean_sentence(sentences[i + 1])
            s = s + " " + next_s
            skip_next = True

        fixed.append(s)

    return fixed


def postprocess_sentences(sentences: List[str]) -> List[str]:
    sentences = fix_broken_parentheses(sentences)

    cleaned = []

    i = 0
    while i < len(sentences):
        s = clean_sentence(sentences[i])

        if not s:
            i += 1
            continue

        if len(s.split()) < 3:
            i += 1
            continue

        if re.search(r"\b(I|II|III|IV|V|VI|VII|VIII|IX|X)\.$", s):
            if i + 1 < len(sentences):
                s = s + " " + clean_sentence(sentences[i + 1])
                i += 1

        cleaned.append(s)
        i += 1

    return cleaned