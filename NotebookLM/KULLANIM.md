# NotebookLM Klasörü, Kullanım

Bu klasör teslim paketine girmez. NotebookLM ile alternatif bir sunum denemek için hazırlandı. Teslim edilecek `Sunum.pptx` şu an hazır ve yönergeye uygun. NotebookLM çıktısını beğenirsen karşılaştırıp onu kullanabilirsin.

## Klasörde ne var

- `KAYNAKLAR/01_Proje_Ozeti.md`: proje kimliği, sayılar, sınıflar, menü, dosya biçimi, 8 gereksinim, kod parçaları.
- `KAYNAKLAR/02_Slayt_Plani.md`: teslim sunumunun 10 slaytlık birebir planı.
- `KAYNAKLAR/03_Konusma_Metni.md`: slayt slayt ezberlenecek konuşma metni.
- `KAYNAKLAR/04_Soru_Cevap.md`: hoca soruları ve cevapları.
- `KAYNAKLAR/05_Kod_Tam.md`: 11 java dosyasının tamamı, 877 satır.
- `KAYNAKLAR/06_ekran1.png` ile `06_ekran4.png`: programın gerçek ekran görüntüleri.
- `PROMPT.md`: NotebookLM'e yapıştırılacak prompt ve ayarlar.
- `KULLANIM.md`: bu dosya.

## Adımlar

1. notebooklm.google.com adresini aç, Google hesabınla gir.
2. Yeni not defteri oluştur, `BLG205 Sunum` gibi bir ad ver.
3. Kaynak ekle, bilgisayardan yükle. `KAYNAKLAR` klasöründeki 9 dosyayı seçip tek seferde yükle.
4. Kaynaklar işlenince Studio panelinde Slide Deck seçeneğine bas.
5. `PROMPT.md` içindeki ayarları yap, promptu yapıştır, üret.
6. Çıkan sunumu incele. Bir slayt bozuksa Revise ile düzelt. PDF veya PowerPoint olarak indir.
7. İndirdiğin dosyayı `Sunum.pptx` ile karşılaştır: slayt sayısı 10 mu, sayılar doğru mu, sınıf ve metot adları doğru mu, kod parçaları kaynakla aynı mı?

## Kontrol listesi (NotebookLM çıktısı için)

- Slayt sayısı tam 10 mu?
- Başlıklar `02_Slayt_Plani.md` ile aynı mı?
- Sayılar doğru mu: gelir 38.000, gider 16.180, net 26.820, başlangıç 5.000, limit 25.000?
- Dosya sayısı 11, paket sayısı 4, satır sayısı 877 mu?
- Sınıf ve metot adları doğru mu?
- Kod parçaları kaynakla aynı mı?
- Türkçe karakterler ve noktalı virgül kuralı uygun mu?
- 10. slaytta dört ekran görüntüsü var mı?
- Kapakta ad, numara, bölüm, tarih var mı?

## Uyarılar

- NotebookLM bazen sayı veya kod uydurur. Her slaytı yukarıdaki listeyle kontrol et.
- Slayt üretimi birkaç dakika sürebilir, bazen 30 dakikayı geçer.
- Ücretsiz hesapta günlük üretim sınırı olabilir.
- Uzunluk Short seçilince 10 slayttan az çıkarsa Default dene. Prompttaki "tam 10 slayt" kuralı her zaman tutmayabilir.
- Sunum dosyasının adı teslimde `Sunum.pptx` olmalı. NotebookLM çıktısını kullanırsan ZIP'i bu dosyayla yeniden üretmen gerekir, o adımı birlikte yaparız.
