# Wikidata Extract

Turkish Wikipedia pagesinden temiz cumleler toplamak icin hazirlanmis kucuk bir veri cikarim pipeline'i. Proje URL listesini gezer, sayfa metnini cikarir, gereksiz Wikipedia bolumlerini keser, cumlelere ayirir, kalite filtresinden gecirir ve benzersiz cumleleri lokal SQLite veritabanina yazar.

## Ozellikler

- `trafilatura` ile web sayfalarindan ana metin cikarimi
- NLTK ile Turkce cumle bolme
- Kaynakca, dis baglantilar ve benzeri dataset disi bolumleri kesme
- Kisa, bozuk, referans/metadata agirlikli veya Turkce olmayan cumleleri filtreleme
- Duplicate cumleleri SQLite tarafinda `UNIQUE` kuralinda tutma
- Genisletilebilir URL havuzu

## Proje Yapisi

```text
.
|-- main.py                    # Pipeline giris noktasi
|-- urls.py                    # Kisa URL listesi
|-- urls_extended.py           # Genis URL listesi
|-- requirements.txt           # Python bagimliliklari
|-- src/
|   |-- extractor.py           # URL'den metin cikarimi
|   |-- postprocess.py         # Temizleme ve tekrar engelleme
|   |-- sentence_splitter.py   # NLTK kurulumu ve cumle bolme
|   |-- quality_filter.py      # Cumle kalite kurallari
|   `-- database.py            # SQLite tablo ve insert islemleri
`-- tests/                     # Test dosyalari
```

## Kurulum

Python 3.8+ ile calistirilabilir.

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

Linux/macOS icin aktivasyon komutu:

```bash
source venv/bin/activate
```

## Kullanim

Pipeline'i calistirmak icin:

```bash
python main.py
```

Calisma sonunda veriler varsayilan olarak `data/sentences_extended.db` dosyasina yazilir. Bu dosya lokaldir ve repoya eklenmez.

## Akis

1. `urls_extended.py` icindeki URL'ler sirayla islenir.
2. `src/extractor.py` sayfa metnini indirip ana icerigi cikarir.
3. `src/postprocess.py` kaynakca ve benzeri bolumleri keser, cumleleri temizler.
4. `src/sentence_splitter.py` metni Turkce cumlelere ayirir.
5. `src/quality_filter.py` dataset icin uygun olmayan cumleleri eler.
6. `src/database.py` benzersiz cumleleri SQLite veritabanina kaydeder.

## Test

```bash
pytest
```

## Notlar

- `data/`, `*.db`, `*.sqlite` ve `*.sqlite3` dosyalari `.gitignore` kapsamindadir.
- Ilk calistirmada NLTK `punkt` ve `punkt_tab` kaynaklarini indirebilir.
- URL havuzunu buyutmek veya daraltmak icin `urls_extended.py` dosyasindaki `URLS_EXTENDED` listesini duzenleyin.
