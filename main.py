from src.extractor import extract_text_from_url
from src.sentence_splitter import setup_nltk, split_into_sentences
from src.postprocess import remove_after_stop_sections, postprocess_sentences
from src.quality_filter import filter_good_sentences
from src.database import create_tables, insert_sentences, get_sentence_count
from urls import URLS


def run_pipeline(url: str):
    print(f"\nURL işleniyor: {url}")

    text = extract_text_from_url(url)

    if text is None:
        print("Text extraction failed, skipped.")
        return []

    text = remove_after_stop_sections(text)

    sentences = split_into_sentences(text)
    sentences = postprocess_sentences(sentences)
    sentences = filter_good_sentences(sentences)

    return sentences


if __name__ == "__main__":
    setup_nltk()
    create_tables()

    total_inserted = 0

    for url in URLS:
        try:
            sentences = run_pipeline(url)

            print(f"Sentence count from this URL: {len(sentences)}")

            if len(sentences) == 0:
                print("No sentence found, skipped.")
                continue

            insert_sentences(url, sentences)

            total_inserted += len(sentences)

            print("Saved to database.")

        except Exception as e:
            print(f"Error while processing URL: {url}")
            print(e)

        print("-" * 50)

    print("\nPipeline finished.")
    print(f"Processed URL count: {len(URLS)}")
    print(f"Inserted sentence count this run: {total_inserted}")
    print(f"Total sentences in DB: {get_sentence_count()}")