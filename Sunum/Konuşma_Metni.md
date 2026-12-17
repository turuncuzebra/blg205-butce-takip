# Konuşma Metni (10 slayt, 10 dakika)

Kullanım notu:

- Her slaytın başındaki **Kod karşılığı** satırı, slaytın altındaki "Kod:" satırıyla birebir aynıdır. Çalışma dosyasında görünür, sunumda okunmaz.
- **Ezber cümle** slaytın ana fikridir. Önce bunu ezberle, gerisini kendi cümlelerinle anlat.
- Slayt başına ortalama 1 dakika, 10. slayttaki demo anlatımı 1,5 dakika.
- Kod adları ASCII okunur: Islem, Gelir, Gider, SabitGider, ButceService, Main.

## Slayt 1 — Kapak

**Kod karşılığı:** (Kod/src/ → 11 dosya · data/islemler.txt → 6 örnek kayıt)

**Ezber cümle:** "Bu proje, gelir ve giderlerini tek yerden takip etmek isteyen bir kullanıcı için yazılmış, saf Java ile çalışan bir bütçe takip uygulamasıdır."

Anlatım:

> Merhaba hocam, ben Cengiz Kılıç, 251205027. Projemin adı Kişisel Gelir Gider ve Bütçe Takip Sistemi. Kullanıcı gelir ve giderlerini tek menüden ekliyor, listeliyor, siliyor ve raporluyor. Kayıtlar metin dosyasında saklanıyor. Harici kütüphane ve veritabanı kullanmadım. Kodun tamamı 11 dosya, 4 paket ve 881 satır. Metotlar kısa Javadoc yorumlarıyla açıklanmış. Sağdaki görüntü programın gerçek çalışması.

Geçiş: "Önce problemi ve kapsamı anlatayım."

## Slayt 2 — Problem ve kapsam

**Kod karşılığı:** (app/Main.java → ornekVerileriYukle, ekle, rapor · service/ButceService.java → butceOzeti, yukle, kaydet · model/ButceHesabi.java → limitAsildiMi)

**Ezber cümle:** "Gelir gider notları dağınık olduğu için tek menüde toplanan, kayıtları dosyada saklayan ve aylık limiti kontrol eden bir uygulama yazdım."

Anlatım:

> Problem şu: gelir ve gider notları defter, mesaj ve banka uygulaması arasında dağınık. Ay sonunda net durum belirsiz. Çözüm olarak tek menüden kayıt ekleyen, listeleyen ve özet çıkaran bir program yazdım. Kayıtlar data/islemler.txt dosyasında kalıcı. Kapsam: 10 işlev var. Ekleme, listeleme, silme, sıralama, özet, tür analizi, iki rapor ve dosya işlemleri. 11 dosya, 4 paket, 881 satır. Tek kullanıcı, konsol arayüz, Türk lirası.

Geçiş: "Bu işlevler hangi sınıflarda, şimdi ona geçiyorum."

## Slayt 3 — Sınıf tasarımı: 11 dosya, 4 paket

**Kod karşılığı:** (src/ → app/Main.java, service/ButceService.java, model/ (7 dosya), exception/ (2 dosya))

**Ezber cümle:** "Dört paket var: app menüyü, service hesaplama ve raporları, model veriyi ve doğrulamayı, exception hataları tutar."

Anlatım:

> Proje dört pakete ayrıldı. app paketinde Main var, sadece menüyü yazar, girdiyi okur ve hata mesajını gösterir. service paketinde ButceService var, hesaplama, listeleme, raporlama ve dosya işlemleri burada. Doğrulama ve bütçe etkisi model sınıflarında. model paketinde yedi dosya var: Islem, Gelir, Gider, SabitGider, Kategori, ButceHesabi ve Raporlanabilir arayüzü. exception paketinde iki özel istisna var. Dosya işlemleri ayrı sınıf değil, ButceService içinde iki metot: yukle ve kaydet. Böylece sınıf sayısı 11'de kaldı. Yönerge iş mantığının main içinde olmamasını istiyor, Main sadece yönlendirme yapıyor.

Geçiş: "Model sınıflarındaki kapsülleme ve kalıtıma bakalım."

## Slayt 4 — Kapsülleme, kalıtım ve soyut sınıf

**Kod karşılığı:** (model/Islem.java → alanlar, setTutar, sayac, butceEtkisi, tip · model/Gelir.java, Gider.java, SabitGider.java → super, @Override, toString)

**Ezber cümle:** "Islem soyut üst sınıf, Gelir ve Gider ondan, SabitGider Gider'den türer. Bütün alanlar private ve setter'lar doğrulama yapar."

Anlatım:

> Islem soyut sınıfı ortak alanları tutar: id, açıklama, tutar, tarih ve kategori. İki soyut metodu var: butceEtkisi ve tip. Gelir bu metotlarda artı tutarı, Gider eksi tutarı döndürür. SabitGider Gider'den türer ve tip metodu "Sabit Gider" döner. Kurucular super ile ortak alanları üst sınıfa devreder, toString alt sınıflarda ezilir. Tüm alanlar private. setTutar sıfır, eksi ve sonsuz tutarı reddeder, setTarih takvimde olmayan tarihi reddeder. Tarih LocalDate olarak saklanır. static sayaç her yeni kayda otomatik numara verir, numara yalnızca kayıt başarıyla eklenince verilir. Numara dosyada saklanır, açılışta en büyük geçerli numaradan devam edilir.

Geçiş: "Soyut sınıfın iki arayüzü daha var."

## Slayt 5 — Çok biçimlilik, arayüz ve sıralama

**Kod karşılığı:** (model/Islem.java → implements, compareTo, raporSatiri · service/ButceService.java → sirala, aylikRapor)

**Ezber cümle:** "Liste Islem tipinde, içinde üç alt sınıf var. Aynı çağrı nesnenin gerçek türüne göre farklı sonuç verir."

Anlatım:

> ButceService listesi ArrayList<Islem> tipinde. İçinde Gelir, Gider ve SabitGider birlikte durur. butceEtkisi çağrıldığında Gelir artı, Gider eksi döner, yani çok biçimlilik çalışır. Islem iki arayüz uygular. Raporlanabilir arayüzü raporSatiri metodunu tanımlar, aylık rapor bu metodu kullanır. Comparable<Islem> arayüzü compareTo metodunu tanımlar, tarihe göre sıralar. Aynı tarihte numara sıralamayı belirler. Tutara göre sıralama ise Comparator ile yapılır. sirala metodu iki sıralamayı tek yerde toplar.

Geçiş: "Hatalı girişlerde ne olduğuna bakalım."

## Slayt 6 — İstisna yönetimi: iki özel istisna

**Kod karşılığı:** (exception/ → GecersizTutarException, KayitBulunamadiException · model/Islem.java → setTutar, setTarih · app/Main.java → ekle, sil · service/ButceService.java → islemSil)

**Ezber cümle:** "İki özel istisna var: geçersiz tutar ve bulunamayan kayıt. Main bunları yakalar, program çökmez, kayıt eklenmez."

Anlatım:

> GecersizTutarException, setTutar içinde tutar sıfır veya eksi olduğunda fırlatılır. KayitBulunamadiException, islemSil içinde numara listede yoksa fırlatılır. Main.ekle metodu kendi try-catch bloğunda tutar, tarih, kategori ve tür hatalarını yakalar. Kategori türü uyumunu servisteki islemEkle denetler. Sayı olmayan tutar için NumberFormatException ayrı yakalanır. Binlik ayırıcı 1.500 yazılınca 1500 olarak okunur. Main döngüsünde silme ve menü hataları için ikinci bir try-catch var. Hata mesajı kısa yazılır, kayıt eklenmez, menüye dönülür. Örneğin sıfır tutarda ekranda "Hata: tutar sifir veya eksi olamaz. Kayit eklenmedi." yazar.

Geçiş: "Verileri hangi koleksiyonlarda tuttuğumu anlatayım."

## Slayt 7 — Koleksiyonlar: ArrayList ve HashMap

**Kod karşılığı:** (service/ButceService.java → islemler, kategoriler, kategoriEkle, kategoriBul, islemSil, kategoriOzeti)

**Ezber cümle:** "Kayıtlar ArrayList içinde, kategoriler HashMap içinde tutulur. Kategori araması tek adımda yapılır."

Anlatım:

> İşlemler ArrayList<Islem> içinde ekleme sırasıyla durur. islemEkle add ile ekler. islemSil for-each döngüsüyle numarayı bulur, remove ile siler ve return ile çıkar. Kategoriler HashMap<String, Kategori> içinde saklanır. Anahtar kategori adının küçük harfidir, böylece Maas ve MAAS aynı kategoriyi bulur. kategoriBul tek satırda HashMap.get çağırır. kategoriOzeti metodu da Stream ile HashMap<String, Double> döndürür.

Geçiş: "Kayıtlar nasıl kalıcı oluyor?"

## Slayt 8 — Dosya işlemleri: data/islemler.txt

**Kod karşılığı:** (service/ButceService.java → DOSYA, yukle, kaydet · app/Main.java → ornekVerileriYukle)

**Ezber cümle:** "Açılışta dosya okunur, çıkışta yazılır. Dosya yoksa program çökmez, örnek verilerle açılır."

Anlatım:

> Dosya yolu ButceService içinde sabit: data/islemler.txt. Her satır bir kayıt, alanlar dikey çizgiyle ayrılır. K satırı kategori, I satırı işlem demek. Her işlem satırında kaydın numarası id alanında durur. Açılışta yukle metodu çağrılır. Dosya yoksa false döner ve Main örnek verileri yükler. Dosya varsa satırlar okunur, her satır ayrı try-catch içinde işlenir, bozuk satır atlanır ve atlanan satır sayısı ekrana uyarı olarak yazılır. Kaydın numarası korunur, sayaç en büyük geçerli numaraya ayarlanır, bozuk satır sayacı büyütmez. Çıkışta kaydet metodu kategorileri ve işlemleri baştan yazar. Açıklama, kaynak ve ödeme yöntemindeki dikey çizgi boşluğa çevrilir. Dosyada BOM varsa atılır, önce kategoriler sonra kayıtlar okunur. Tutarlar nokta ayırıcıyla yazılır.

Geçiş: "Lambda ve Stream kullanımına geçiyorum."

## Slayt 9 — Lambda ve Stream

**Kod karşılığı:** (service/ButceService.java → toplamGelir, toplamGider, sonAy, aylikGider, tipAnalizi, sirala, kategoriOzeti, aylikRapor · model/Islem.java → butceEtkisi · model/Raporlanabilir.java → raporSatiri)

**Ezber cümle:** "Toplamlar, sıralama ve raporlar Stream ile yazıldı. Yönerge en az iki Stream işlemi istiyor, bende sekiz metotta var."

Anlatım:

> toplamGelir ve toplamGider filter, mapToDouble ve sum kullanır. sonAy kayıtların ayını YearMonth olarak alır, map, max ve orElse ile en son ayı bulur. aylikGider o ayın giderlerini toplar. tipAnalizi filter ve count ile türleri sayar. sirala sorted ve collect kullanır, tutara göre sıralamada Comparator devreye girer. kategoriOzeti groupingBy ve summingDouble ile kategori toplamlarını çıkarır. aylikRapor filter, sorted, map ve collect ile rapor satırlarını üretir. Lambda olarak i -> i.butceEtkisi() > 0, metot referansı olarak Islem::butceEtkisi kullanılır.

Geçiş: "Son olarak menüyü ve demoyu göstereyim."

## Slayt 10 — Demo ve özet

**Ezber cümle:** "Menüde sekiz işlev var, sıfır çıkıştır ve kaydeder. Sekiz zorunlu gereksinim tamam, kod 881 satır."

Anlatım:

> Menü tek satır: 1 listele, 2 özet, 3 tür analizi, 4 gelir ekle, 5 gider ekle, 6 sil, 7 sırala, 8 raporlar, 0 çıkış. Canlı demoda altı örnek kayıt yüklü açılır. Özet gösterilir: gelir 38.000, gider 16.180, net 26.820, limit 25.000, sınır aşılmadı. Gelir eklemede sıfır tutar denenir, hata mesajı görünür. Gider eklemede 1.500 yazılıp sabit gider seçilir. Aylık raporda 11.2026 seçilir. Çıkışta kayıtlar dosyaya yazılır. Özetle: sekiz zorunlu gereksinim tamam, 11 dosya, 4 paket, 881 satır, 19 JUnit testi, Javadoc ve Git hazır. Teşekkürler.

## Olası takılmalar ve kısa cevaplar

- **Kod neden 881 satır?** İlk sürüm 300 satırdı. Satırları tek işlem yapacak şekilde açtım ve her metoda Javadoc yorumu ekledim. Yönerge satır sınırı koymuyor. Amaç, her satırı savunulabilir tutmak. İşlevlerin tamamı var, fazlalık yok.
- **JUnit testi var mı?** Evet, test/ButceServiceTest.java içinde 19 JUnit 5 testi var, tamamı geçti.
- **Son kontrolde hangi hataları düzelttin?** Eksi net bakiye işareti, kaynak ve ödemede dikey çizgi, UTF-8 BOM, kategori sırası, KİRA gibi Türkçe büyük İ, boş ay raporu, geçersiz sıralama seçimi ve kategorisiz dosya. İkinci incelemede binlik ayırıcı, sabit gider menüsü, kalıcı kayıt numarası, servis düzeyinde tür denetimi, atlanan satır uyarısı, ay doğrulaması, sabit gider gün tutarlılığı ve LocalDate geçişi eklendi. Üçüncü incelemede bozuk dosyadaki geçersiz kaydın sayacı büyütmesi ve Windows konsolunda Türkçe girişin bozulması düzeltildi. Dördüncü incelemede UTF-8 olmayan varsayılan kodlamada yönlendirilmiş girişin bozulması ve sayaç sınırında negatif numara üretilmesi düzeltildi.
- **Dosya sınıfı neden yok?** Dosya işlemleri iki metot, ButceService içinde. Ayrı sınıf açmak 11 dosyayı 12'ye çıkarır, kazanç getirmez.
- **Ay seçimi neden yok?** Özet, kayıtlardaki en son ayı otomatik bulur. Aylık rapor ayı kullanıcıdan ister.
- **Tutar aralığı raporu neden yok?** Yönerge böyle bir rapor istemiyor. Kategori özeti ve aylık rapor yeterli.
- **31.02.2026 girilirse ne olur?** setTarih LocalDate ile STRICT çözümleme yapar, tarihi reddeder.
- **Tutar 0 girilirse ne olur?** setTutar GecersizTutarException fırlatır, Main yakalar, kayıt eklenmez.
- **Tutar Infinity girilirse ne olur?** setTutar Double.isFinite kontrolüyle reddeder, kayıt eklenmez.
- **Boş kaynak veya ödeme girilirse ne olur?** Kurucu istisna fırlatır, Main yakalar, kayıt eklenmez.
- **Kategori satırı bozuksa ne olur?** setAd ve setTip istisna fırlatır, yukle satırı atlar.
- **Dosya silinirse ne olur?** yukle false döner, Main örnek verileri yükler, program çalışmaya devam eder.
- **Aynı tarihli kayıtlar nasıl sıralanır?** compareTo önce tarihe, eşitlikte numaraya bakar.
- **SabitGider neden iki kez sayılmıyor?** tipAnalizi önce SabitGider sayar, Gider sayımında SabitGider dışarıda bırakılır.
- **Kod nasıl bu kadar okunur yazıldı?** Kısa metotlar, satır başına tek işlem, anlamlı adlar, metot Javadoc'ları ve Java 17 switch kullanıldı.
