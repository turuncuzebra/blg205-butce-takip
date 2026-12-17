# Kişisel Gelir Gider ve Bütçe Takip Sistemi

BLG205 Nesne Tabanlı Programlamaya Giriş, dönem projesi
Cengiz Kılıç, 251205027
İstanbul Rumeli Üniversitesi, Yapay Zekâ ve Makine Öğrenmesi

Konsol tabanlı, veritabanı kullanmayan, verisini metin dosyasında tutan bir bütçe
takip uygulaması. Saf Java, çalışan kodda harici kütüphane yok. Kod 11 dosya, 4 paket
ve 881 satırdır. Sınıf ve metotlar kısa Javadoc yorumlarıyla açıklanmıştır.

**Depo:** https://github.com/turuncuzebra/blg205-butce-takip

## Ekran görüntüleri

Menü ve kayıtlı işlemlerin listesi:

![Menü ve işlem listesi](00_Kapak/ekran/ekran1.png)

Bütçe özeti ve işlem türü analizi:

![Bütçe özeti](00_Kapak/ekran/ekran2.png)

Hatalı tutar girişinde özel istisna yakalanır, kayıt eklenmez:

![Hatalı tutar](00_Kapak/ekran/ekran3.png)

Tutara göre sıralı listeleme:

![Sıralı liste](00_Kapak/ekran/ekran4.png)

## Durum

| Aşama | Tarih | Durum |
|---|---|---|
| Ara teslim (UML, iskelet kod, kalan işler planı) | 16 Kasım 2026 | Tamamlandı |
| Final teslimi | 18 Aralık 2026 | Tamamlandı |
| Sunum | 23 Aralık 2026 | Hazır |

## Klasör yapısı

```
Rapor.pdf            final raporu, kapak ve ekler hariç 15 içerik sayfası,
                     Ek A UML ve Ek B konsol çıktıları
Sunum.pptx           on slaytlık sunum (16:9)
README.txt           derleme, çalıştırma ve test talimatları
UML/                 UML sınıf diyagramı (pdf, png, svg, üreteç betiği)
Kod/src/             java kaynak kodları, 11 dosya, 4 paket, 881 satır
Kod/data/            örnek veri dosyası, islemler.txt
Kod/javadoc/         sınıf ve metot belgeleri (index.html)
Kod/konsol-kayitlari/ rapora giren gerçek çalışma çıktıları
test/                JUnit testleri (ButceServiceTest.java, 19 test), konsol kayıtları
Sunum/               konuşma metni ve soru cevap listesi
00_Kapak/            rapor üreteçleri, terminal görüntüleme betiği ve
                     ekran görüntüleri (ekran/ klasörü)
Kalan_Isler/         ara teslim çalışma takvimi
```

Teslim ZIP'i yönergedeki düzene göre kökte `src/`, `data/`, `README.txt`,
`UML.png`, `UML.pdf`, `Rapor.pdf`, `Sunum.pptx` ve `javadoc/` içerir.
Test klasörü ve `.md` belgeler ayrıca depoda bulunur.

## Derleme ve çalıştırma

Bu sürüm JDK 25 ve Temurin JDK 17.0.20.1 ile derlenip çalıştırıldı. 64 kullanıcı senaryosu ve 19 JUnit testi iki sürümde de geçti.

```
cd Kod
javac -encoding UTF-8 -d build src/model/*.java src/exception/*.java src/service/*.java src/app/*.java
java -cp build app.Main
```

Paketteki ZIP düzeninde aynı komutlar `src` ve `data` klasörlerinin bulunduğu
kökte çalıştırılır. `data/islemler.txt` yolu çalışma klasörüne göredir; programı
bu kökten çalıştırın.

## Testler

JUnit 5 testleri `test/ButceServiceTest.java` dosyasındadır, 19 test vardır. Dosya testleri veri dosyasını yedekleyip geri yükler. Konsol kanıtları `test/konsol_kayitlari/` klasöründe ve JUnit özeti `test/junit_sonuc.txt` dosyasındadır.
Test kütüphanesi yalnızca test içindir, uygulama çalışırken kullanılmaz.

```
cd BLG205_Final_Proje
javac -encoding UTF-8 -d Kod/build src/model/*.java src/exception/*.java src/service/*.java src/app/*.java
javac -encoding UTF-8 -cp "Kod/build;test/lib/junit-platform-console-standalone-1.11.4.jar" -d test/build test/ButceServiceTest.java
java -jar test/lib/junit-platform-console-standalone-1.11.4.jar execute -cp "Kod/build;test/build" --scan-class-path
```

## Sınıflar

`model` paketi: Islem (soyut), Gelir, Gider, SabitGider, Kategori, ButceHesabi, Raporlanabilir
`exception` paketi: GecersizTutarException, KayitBulunamadiException
`service` paketi: ButceService (hesaplama, raporlar ve dosya işlemleri)
`app` paketi: Main

Kalıtım zinciri üç seviyeli: Islem → Gider → SabitGider.

## Özellikler

- 11 dosya (10 sınıf, 1 arayüz), 4 paket, 881 satır (672 çalışan kod, 101 açıklama, 108 boş),
  bütün alanlar private
- Doğrulamalı ve final setter metotları, geçersiz tutarda özel istisna
- Tarih LocalDate, ay bilgisi YearMonth ile tutulur; 31.02.2026 gibi tarihler reddedilir
- Otomatik sıra numarası için static sayaç, static para biçimleme metodu; başarısız ekleme ve bozuk dosya satırı numara tüketmez
- Kayıt numarası dosyaya yazılır, açılışta korunur; sayaç en büyük geçerli numaradan devam eder, sayaç sınırında yeni kayıt reddedilir
- Windows konsolunda Türkçe giriş konsolun kodlamasıyla okunur, yönlendirilmiş akışta her zaman UTF-8 kullanılır
- Soyut sınıf ve iki soyut metot, alt sınıflarda ezilmiş; dosya satırı da çok biçimli üretilir
- Üst sınıf türünden liste ile çok biçimlilik
- Raporlanabilir arayüzü ve Comparable ile sıralama, Comparator ile tutara göre sıralama
- GecersizTutarException ve KayitBulunamadiException, try-catch blokları
- ArrayList ve HashMap ile kayıt ve kategori yönetimi
- Kategori türü ile işlem türü uyumu serviste denetlenir, dosyadan yüklemede de geçerlidir
- Dosya işlemleri: data/islemler.txt, dosya yoksa çökmeden örnek veri, UTF-8 BOM ve
  bozuk satır dayanıklılığı, atlanan satır sayısı uyarısı
- Tutar girişinde virgül ondalık, nokta + üç haneli kalıp binlik ayırıcı sayılır (1.500 → 1500)
- Gider eklerken "Sabit gider mi?" sorusuyla SabitGider nesnesi oluşturulur, gün tarihten alınır
- Aylık raporda ay biçimi MM.yyyy olarak doğrulanır
- Lambda ve Stream ile toplam, filtre, sıralama, kategori özeti, aylık rapor
- Menü: listeleme, bütçe özeti, tür analizi, gelir ve gider ekleme, kayıt silme,
  sıralı listeleme, iki rapor, çıkışta kaydetme
- Javadoc belgeleri, 19 JUnit testi ve Git üzerinde düzenli commit geçmişi

## Notlar

- Kaynak dosyalar ASCII tutuldu, belgeler tam Türkçe karakter kullanır.
- Yapay zekâ kullanımı raporun 9.1 bölümünde araç ve bölüm bazında açıklanmıştır.
- Hocanın sınıf grubundaki yazılı duyurusuna göre demo videosu istenmiyor.
  Sunum sözlü yapılacak.
