# NotebookLM Promptu

## Önce ayarlar

1. notebooklm.google.com adresinde yeni bir not defteri aç.
2. Kaynak olarak `KAYNAKLAR` klasöründeki 9 dosyayı tek seferde yükle: 01, 02, 03, 04, 05 numaralı belgeler ve ekran1 ile ekran4 arası 4 görsel.
3. Studio panelinde **Slide Deck** seçeneğine bas.
4. Ayarlar:
   - Format: **Presenter Slides** (konuşurken kullanılacak sade sunum)
   - Dil: **Türkçe**
   - Uzunluk: **Short** dene. 10 slayttan az çıkarsa **Default** ile yeniden üret.
   - Kaynaklar: hepsi seçili olsun.
5. Aşağıdaki promptu olduğu gibi kopyala, prompt kutusuna yapıştır ve üret.

## Prompt (kopyala yapıştır)

Bu not defterindeki kaynaklardan, BLG205 dönem projesi için tam 10 slaytlık Türkçe bir sunum hazırla. Sunum 23 Aralık 2026'da 10 dakika içinde anlatılacak. Dinleyenler dersi alan öğrenciler ve öğretim üyesi. Slaytlar konuşurken destek olacak, okunacak metin yığını olmayacak.

Slayt sırası ve başlıkları aynen şöyle olsun:

1. Kapak: Kişisel Gelir Gider ve Bütçe Takip Sistemi. Öğrenci Cengiz Kılıç, 251205027, Yapay Zekâ ve Makine Öğrenmesi, 18 Aralık 2026.
2. Problem ve kapsam
3. Sınıf tasarımı: 11 dosya, 4 paket
4. Kapsülleme, kalıtım ve soyut sınıf
5. Çok biçimlilik, arayüz ve sıralama
6. İstisna yönetimi: iki özel istisna
7. Koleksiyonlar: ArrayList ve HashMap
8. Dosya işlemleri: data/islemler.txt
9. Lambda ve Stream
10. Demo ve özet

İçerik kuralları:

- Slayt 3'te paket diyagramını kutu ve oklarla göster: app Main, service ButceService, data/islemler.txt (ButceService içinde yukle ve kaydet), model 7 dosya, exception 2 dosya. Hesaplama, listeleme ve raporların ButceService içinde, doğrulamanın model sınıflarında olduğunu yaz. Ayrı bir dosya sınıfı yoktur.
- Slayt 4'te kalıtım şemasını göster: Islem (soyut) üstte, Gelir ve Gider altta, SabitGider Gider'in altında. Kapsülleme, doğrulamalı setter, static sayaç maddelerini yaz.
- Slayt 5'te Raporlanabilir ve Comparable<Islem> arayüzlerini, çok biçimliliği ve iki sıralamayı anlat.
- Slayt 6'da iki özel istisnayı ve try-catch akışını anlat.
- Slayt 7'de ArrayList ve HashMap kullanımını anlat. Kategoriler HashMap içindedir.
- Slayt 8'de data/islemler.txt dosya biçimini örnek satırlarla göster. yukle ve kaydet metotları ButceService içindedir.
- Slayt 9'da lambda ve Stream metot tablosunu ver.
- Slayt 10'da menüyü listele, dört ekran görüntüsünü (ekran1, ekran2, ekran3, ekran4) kullan ve kapanış cümlesini yaz.
- Her slaytta en fazla 5 madde olsun. Maddeler kısa olsun, uzun paragraf yazma.
- Türkçe yaz. Noktalı virgül kullanma.
- Sınıf ve metot adlarını kaynaktaki gibi ASCII yaz: Islem, Gelir, Gider, SabitGider, Kategori, ButceHesabi, Raporlanabilir, ButceService, Main, GecersizTutarException, KayitBulunamadiException, butceEtkisi, setTutar, setTarih, toplamGelir, aylikRapor, kategoriOzeti, kategoriBul, islemSil, compareTo, raporSatiri, yukle, kaydet, sirala, sonAy, aylikGider, tipAnalizi.
- Kaynaklarda olmayan sayı, sınıf, metot veya iddia ekleme. Sayılar şöyle: başlangıç 5.000 TL, gelir 38.000 TL, gider 16.180 TL, net 26.820 TL, aylık limit 25.000 TL, 6 örnek kayıt, 5 kategori, 11 dosya, 4 paket, 877 satır, 10 işlev, 2 rapor, 8 zorunlu gereksinim.
- Renk paleti: krem zemin, bordo başlık ve vurgu çizgisi, koyu yeşil metin, kod parçaları için koyu gri kutu. Sade ve ciddi bir görünüm olsun. 16:9 yatay.
- Her slaytta ince bir bordo alt çizgi ve sağ üstte "1 / 10" gibi slayt numarası olsun.
- Slaytlara "Kod:" diye başlayan ek açıklama satırı ekleme. Bu satırlar ayrı çalışma dosyasında var.

Son olarak tüm slaytları tutarlılık için kontrol et: dosya sayısı 11, paket sayısı 4, satır sayısı 877, menü 8 işlev ve 0 çıkış, slayt sayısı tam 10 olsun.

## Video Overview istersen (isteğe bağlı)

Studio panelinde Video Overview seçeneğini seç. Format Explainer, dil Türkçe, uzunluk kısa veya orta olsun. Prompt olarak şunu yaz:

"Bu projeyi 8 dakikalık bir Türkçe tanıtım videosu gibi anlat. Sırayla şunları anlat: projenin amacı, 4 paket ve 11 dosya, kapsülleme ve kalıtım, arayüz ve sıralama, istisnalar, ArrayList ve HashMap, dosya işlemleri, lambda ve Stream, kısa demo anlatımı ve kapanış. Sayılar ve sınıf adları kaynaklardaki gibi kalsın. Sade Türkçe kullan, noktalı virgül kullanma."

Video Overview çıktısı sözlü sunumun yerine geçmez, sadece çalışmak için faydalı olur.
