from src.extractor import extract_text_from_url
from src.sentence_splitter import setup_nltk, split_into_sentences
from src.postprocess import remove_after_stop_sections, postprocess_sentences
from src.quality_filter import filter_good_sentences
from src.database import init_db, insert_sentence, get_sentence_count
from urls_extended import URLS_EXTENDED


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
    init_db()

    total_inserted = 0
    processed_url_count = 0

    for url in URLS_EXTENDED:
        try:
            processed_url_count += 1

            sentences = run_pipeline(url)

            print(f"Sentence count from this URL: {len(sentences)}")

            if len(sentences) == 0:
                print("No sentence found, skipped.")
                print("-" * 50)
                continue

            before_count = get_sentence_count()

            for sentence in sentences:
                insert_sentence(
                    sentence=sentence,
                    source_url=url,
                    source_type="wiki"
                )

            after_count = get_sentence_count()
            inserted_now = after_count - before_count
            total_inserted += inserted_now

            print(f"Saved to database. New inserted: {inserted_now}")

        except Exception as e:
            print(f"Error while processing URL: {url}")
            print(e)

        print("-" * 50)

    print("\nPipeline finished.")
    print(f"Processed URL count: {processed_url_count}")
    print(f"Inserted sentence count this run: {total_inserted}")
    print(f"Total sentences in DB: {get_sentence_count()}")