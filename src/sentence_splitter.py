from typing import List
import nltk
from nltk.tokenize import sent_tokenize


def setup_nltk() -> None:
    nltk.download("punkt")
    nltk.download("punkt_tab")


def split_into_sentences(text: str) -> List[str]:
    return sent_tokenize(text, language="turkish")