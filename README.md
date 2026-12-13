# BLM101_26360859009_YavuzSelimUlucay

## Öğrenci Bilgileri:
- Ad Soyad: Yavuz Selim Uluçay
- Öğrenci Numarası: 26360859009
- Ders: BLM101 

## Proje Konusu
**5.Grup - Karakter Temsili ve Metin Gizleme(ASCII & Sezar)**


Bu projede kullanıcıdan alınan ASCII tablosundaki karakterler ile yazılmış bir metnin her karakterini: karakter, onluk(decimal), ikilik(binary) gösterimi olan bir ASCII tablosu halinde oluşturur. Ayrıca modüler aritmetik kullanarak kullanıcıdan aldığımız metni ve kaydırma anahtarını Sezar algoritmasına göre şifreleme ve çözme işlemleri yapılır.

## Kurulum ve Çalıştırma
- Gereksinim: Python 3.8 veya üzeri (herhangi bir ek kütüphaneye ihtiyaç yoktur)
  
- Çalıştırma: Reponun bulunduğu dizinin terminalini açıp aşağıdaki komutu çalıştırın:
`python src/ASCII-ve-SEZAR-SIFRELEME.py`

## Proje ve Algoritma Açıklaması
- Algoritma 3 seçenekten oluşuyor: ASCII tablosu yazdırma, Sezar şifreleme ve Sezar çözme
- `ascii_tablosu_yazdir(metin)` : Kullanıcıdan alınan metin her karakterine önce ASCII kontrolü yapılıyor eğer sorun yoksa devamında `ord()` komutu ile onluk karşılığını alır ardından `format(onluk,'08b')` komutu ile ikilik karşılığını alıyor. Her karakter için bu işlemi yaparak karakter, onluk ve ikilik içeren bir ASCII tablosu yazıyor.

- `sezar_sifreleme(metin, kaydirma_anahtar)` : Kullanıcıdan alınan metni büyük harfleri ve küçük harfleri kullanıcıdan alınan anahtar kadar kaydırıyor metni şifreliyor. Taşma olmaması içinde `% 26` işlemiyle kullanılıyor. Rakam, sembol ve noktalama işaretlerini aynı şekilde yazıyor.

- `sezar_cozme(metin, kaydirma_anahtar)` : Kullanıcıdan alınan şifreli metni kullanıcıdan alınan anahtar kadar geri sararak çözer. Taşma olmaması içinde `% 26` işlemiyle kullanılıyor. Rakam, sembol ve noktalama işaretlerini aynı şekilde yazıyor.
- `menu()` : Kullanıcıya 0-3 arası konsol menüsü sunar, hatalı girilen seçenekleri ve kaydırma anahtarlarını yakalar tekrar giriş ister, kaydırma anahtarının `% 26` işlemi yapılarak anahtar 0-25 arasına indirgenir.

## Repo Dosyası  
- `src/ASCII-ve-SEZAR-SIFRELEME.py` - Python kaynak kodu

- `sunum.pdf` - Proje sunumu

- `README.md` - Proje dokümantasyonu

