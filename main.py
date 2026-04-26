from src.extractor import extract_text_from_url
from src.sentence_splitter import setup_nltk, split_into_sentences
from src.postprocess import remove_after_stop_sections, postprocess_sentences
from src.quality_filter import filter_good_sentences


def run_pipeline(url: str):
    text = extract_text_from_url(url)

    if text is None:
        print("Text extraction failed.")
        return []

    text = remove_after_stop_sections(text)

    sentences = split_into_sentences(text)
    sentences = postprocess_sentences(sentences)
    sentences = filter_good_sentences(sentences)

    return sentences


if __name__ == "__main__":
    setup_nltk()

    url = input("URL gir: ").strip()

    sentences = run_pipeline(url)

    print(f"\nTotal Sentence : {len(sentences)}")
    print("-" * 50)

    for i, sentence in enumerate(sentences, 1):
        print(i, sentence)