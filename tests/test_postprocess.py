from src.postprocess import clean_sentence, postprocess_sentences, remove_after_stop_sections


def test_clean_sentence_removes_reference_marks_and_spacing():
    sentence = "Bu bir deneme cumlesidir [12] ."

    assert clean_sentence(sentence) == "Bu bir deneme cumlesidir."


def test_postprocess_sentences_deduplicates_case_insensitively():
    sentences = [
        "Ayni cumle burada yer alir.",
        "ayni cumle burada yer alir.",
        "Baska bir cumle burada yer alir.",
    ]

    assert postprocess_sentences(sentences) == [
        "Ayni cumle burada yer alir.",
        "Baska bir cumle burada yer alir.",
    ]


def test_remove_after_stop_sections_cuts_wikipedia_footer_sections():
    text = "Ana icerik burada.\nKaynakca\nKaynak satiri."

    assert remove_after_stop_sections(text) == "Ana icerik burada."
