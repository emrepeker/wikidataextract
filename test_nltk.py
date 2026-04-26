import nltk
from nltk.tokenize import sent_tokenize

nltk.download("punkt")
nltk.download("punkt_tab")

text = """
Türkiye'de yapay zeka çalışmaları hızla artıyor. Bu alanda veri çok önemli.
Biz URL'lerden metin çekip cümle cümle ayıracağız. Sonra bunları veritabanına kaydedeceğiz.
"""

sentences = sent_tokenize(text, language="turkish")

for i, sentence in enumerate(sentences, start=1):
    print(i, sentence)