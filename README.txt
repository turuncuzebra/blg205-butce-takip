BLG205 NESNE TABANLI PROGRAMLAMAYA GİRİŞ
Kişisel Gelir Gider ve Bütçe Takip Sistemi, Final
Cengiz Kılıç, 251205027, Yapay Zekâ ve Makine Öğrenmesi

1) ORTAM
   JDK    : JDK 25 ve Temurin JDK 17.0.20.1 ile derlendi ve çalıştırıldı.
            Kod 17 ve üzeri tüm sürümlerde derlenir.
   IDE    : Zorunlu değil, komut satırı yeterli. IntelliJ IDEA veya Eclipse
            ile src klasörü kaynak olarak gösterilebilir.

2) DERLEME (src ve data klasörlerinin bulunduğu kökte)
   javac -encoding UTF-8 -d build src/model/*.java src/exception/*.java src/service/*.java src/app/*.java

3) ÇALIŞTIRMA (aynı kökte)
   java -cp build app.Main

   data/islemler.txt yolu çalışma klasörüne göredir. Programı src ve data
   klasörlerinin bulunduğu kökten çalıştırın.

4) MENÜ
   1) Listele
   2) Özet
   3) Tür analizi
   4) Gelir ekle
   5) Gider ekle (sabit gider mi sorusu sorulur)
   6) Sil
   7) Sırala (1 tarih, 2 tutar)
   8) Raporlar (1 kategori özeti, 2 aylık rapor)
   0) Çıkış (kaydeder)

5) VERİ DOSYASI
   Kayıtlar data/islemler.txt dosyasında tutulur. Program açılışta bu dosyayı
   okur, çıkışta yazar. Dosya yoksa program çökmez, ekrana mesaj yazar ve
   örnek verilerle açılır. Örnek veri dosyada hazır gelir.
   Her kaydın numarası (id) dosyada saklanır, açılışta korunur. Başarısız ekleme
   denemesi numara tüketmez. Bozuk satırlar atlanır, atlanan satırın numarası
   sayacı büyütmez ve ekrana "Uyari: N satir okunamadi, atlandi." yazılır.
   Sayaç sınırına ulaşılırsa yeni kayıt reddedilir, negatif numara üretilmez.

6) TESTLER (JUnit 5, 19 test, ek puan)
   src, data ve test klasörlerinin bulunduğu kökte:
   javac -encoding UTF-8 -cp "build;test/lib/junit-platform-console-standalone-1.11.4.jar" -d test/build test/ButceServiceTest.java
   java -jar test/lib/junit-platform-console-standalone-1.11.4.jar execute -cp "build;test/build" --scan-class-path
   Test kütüphanesi yalnızca test içindir, uygulama çalışırken kullanılmaz.
   Dosya testleri data/islemler.txt dosyasını geçici olarak değiştirir ve test
   sonunda özgün içeriği geri yükler. Test kanıtları: test/konsol_kayitlari/
   (14 konsol oturumu) ve test/junit_sonuc.txt (JUnit özeti).

7) KODLAMA
   Kaynak dosyalar ASCII tutulmuştur, böylece bölge ayarı ve konsol kodlaması
   farklı olan makinelerde derleme ve çıktı bozulmaz. Konsol girişi Windows
   konsolunda konsolun kendi kodlamasıyla, yönlendirilmiş akışta her zaman
   UTF-8 ile okunur. Belgeler tam Türkçe karakter kullanır.

8) PAKET İÇERİĞİ (teslim ZIP'i kök düzeni)
   src/          on bir java dosyası, dört paket, 881 satır
   data/         örnek veri dosyası, islemler.txt
   javadoc/      sınıf ve metot belgeleri (index.html tarayıcıda açılır)
   README.txt    bu dosya
   UML.png       UML sınıf diyagramı
   UML.pdf       UML sınıf diyagramı, A3 yatay
   Rapor.pdf     final raporu
   Sunum.pptx    on slaytlık sunum
   test/         19 JUnit testi, test kütüphanesi, konsol kayıtları, JUnit sonucu

9) GITHUB DEPOSU
   https://github.com/turuncuzebra/blg205-butce-takip

10) VİDEO
   Hocanın sınıf grubundaki yazılı duyurusuna göre demo videosu istenmiyor.
   Sunum sözlü yapılacak.
