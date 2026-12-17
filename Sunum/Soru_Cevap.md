# Soru Cevap Listesi

Sunumdan sonra gelebilecek sorular ve kısa cevaplar. Kod adları ASCII yazıldı.

## Genel ve tasarım

**S: Projenin amacı ne?**
C: Gelir ve giderleri tek menüden takip etmek, bütçe özetini ve aylık limit durumunu göstermek, kayıtları dosyada kalıcı tutmak.

**S: Kod kaç satır?**
C: 11 dosya, 4 paket, toplam 881 satır. Bunun 668'ü çalışan kod, 101'i açıklama ve Javadoc, 108'i boş satır.

**S: Yönerge satır sınırı koyuyor mu?**
C: Hayır, yönerge satır sayısı için sınır koymuyor. Ben sunumda savunabileceğim en sade ve okunur sürümü yazdım.

**S: Neden bu kadar sade tuttun?**
C: Geçen yıl 2000 satırı geçen bir projede sunumda zorlandım. Bu kez her satırı açıklayabileceğim, metotları kısa ve okunur bir tasarım kurdum. İşlevlerin tamamı duruyor.

**S: Kaç sınıf var?**
C: 10 sınıf ve 1 arayüz dosyası, toplam 11 dosya. Sınıflar: Islem, Gelir, Gider, SabitGider, Kategori, ButceHesabi, ButceService, Main ve iki istisna. Arayüz dosyası: Raporlanabilir. Islem ayrıca JDK'nın Comparable<Islem> arayüzünü uygular.

**S: Kaç paket var?**
C: Dört paket: model, exception, service, app.

**S: Neden 4 paket, neden 5 değil?**
C: Dosya işlemleri için ayrı sınıf açmadım, yukle ve kaydet ButceService içinde. Böylece repository paketi kalmadı, dosya biçimi tek yerde okunuyor.

**S: İş mantığı nerede?**
C: Hesaplama, listeleme, sıralama, raporlar ve dosya işlemleri ButceService içinde. Doğrulama ve bütçe etkisi model sınıflarında. Main yalnızca menüyü yazar, kullanıcıdan veri okur, hata mesajını gösterir ve örnek verileri yükler.

**S: Main'de neden iş mantığı var gibi görünüyor?**
C: Main.ekle girdiyi okur, tutarı tutarCoz ile sayıya çevirir, sabit gider seçimini alır, sonucu ekrana yazar. Doğrulamayı model ve servis yapar. Tür uyumunu islemEkle denetler. Hesaplama, listeleme, sıralama ve raporlar ButceService içindedir.

**S: Hangi sınıf ne iş yapar?**
C: Islem ortak kayıt alanlarını ve doğrulamayı, Gelir ve Gider bütçe etkisini, SabitGider ödeme gününü, Kategori kategori bilgisini, ButceHesabi hesap bilgilerinin doğrulamasını ve limit kontrolünü, ButceService hesaplama ve raporları, Main arayüzü tutar.

**S: Nesne yönelimli programlamanın hangi ilkeleri var?**
C: Kapsülleme, kalıtım, soyutlama, çok biçimlilik ve arayüz kullanımı var. Raporun 3. bölümünde her biri kodla eşleştirildi.

**S: Neden tasarım deseni kullanmadın?**
C: Yönerge istemiyor, küçük projede gereksiz karmaşıklık olurdu. Kaynakçada yalnızca kavram için geçiyor.

**S: Harici kütüphane var mı?**
C: Yok. Yalnızca JDK'nın standart sınıfları kullanıldı: java.util, java.nio.file, java.time, java.util.stream.

**S: Veritabanı neden yok?**
C: Yönerge dosya işlemleri istiyor. Düz metin dosyası yeterli, kurulum gerektirmiyor.

**S: Proje bireysel mi?**
C: Evet, bireysel proje. Tüm tasarım, kod, test ve belgeler bana ait.

## Kapsülleme, kalıtım, soyut sınıf

**S: Kapsüllemeyi nasıl sağladın?**
C: Islem, Kategori ve ButceHesabi içindeki tüm alanlar private. Erişim getter ve setter ile. Setter'lar değeri doğrulamadan atamaz.

**S: setTutar nasıl doğrulama yapıyor?**
C: `if (!(tutar > 0) || !Double.isFinite(tutar)) throw new GecersizTutarException(...)` satırı sıfırı, eksiyi, NaN ve sonsuz (Infinity) değerini reddeder.

**S: setTarih nasıl doğrulama yapıyor?**
C: LocalDate.parse ile dd.MM.uuuu biçimini STRICT çözümleme ile denetler. 31.02.2026 gibi takvimde olmayan tarih reddedilir.

**S: setAciklama boş metni kabul ediyor mu?**
C: Hayır. null veya boş metinde IllegalArgumentException fırlatır, metni trim ederek saklar.

**S: Kategori tipi yanlış girilirse ne olur?**
C: setTip yalnızca GELIR veya GIDER değerini kabul eder, diğer değerde IllegalArgumentException fırlatır. Girilen değer trim edilip büyük harfe çevrilir, bölge ayarından bağımsız olması için Locale.ROOT kullanılır. setAd da boş adı reddeder.

**S: Kategori adı büyük harfle yazılınca ne olur?**
C: anahtar metodu adı trim eder, Türkçe büyük İ ve küçük ı harflerini i'ye çevirir, sonra Locale.ROOT ile küçük harfe çevirir. KIRA, KİRA ve kıra aynı kategoriyi bulur.

**S: ButceHesabi kurucusu doğrulama yapıyor mu?**
C: Evet. Boş ad, boş numara, negatif bakiye, sıfır veya eksi limit ve sonsuz değerler IllegalArgumentException fırlatır.

**S: static alan nerede?**
C: Islem.sayac. Geçerli kayda otomatik numara ilk getId çağrıldığında verilir. ButceService.DOSYA da static sabittir.

**S: static metot nerede?**
C: Islem.paraYaz tutarı iki basamaklı yazar. Main.satir, Main.sil, Main.rapor, Main.ekle ve Main.ornekVerileriYukle de static metotlardır.

**S: Sayaç neden doğrulamadan sonra artıyor?**
C: Hatalı girişte numara tüketilmesin diye. Kurucu önce setter'ları çağırır, alt sınıf alanları da doğrulandıktan sonra kayıt islemEkle içinde eklenirken getId çağrılır. Başarısız girişte ve bozuk dosya satırında getId çağrılmadığı için numara tüketilmez. Dosyadan yüklenen geçerli kayıtlarda eski numara korunur, sayaç en büyük geçerli numaraya ayarlanır.

**S: Bozuk dosyadaki geçersiz kayıt numarayı etkiliyor mu?**
C: Hayır. Bozuk satır atlanır, numarası sayaca işlenmez. Geçerli yüksek numaralı kayıt korunur, yeni kayıt en büyük geçerli numaranın bir fazlasını alır.

**S: Windows konsolunda Türkçe karakter girilebiliyor mu?**
C: Evet. Main, System.console() varsa konsolun kendi kodlamasını kullanır. Windows cmd'de bu cp857 olur. Girdi yönlendirilmişse varsayılan karakter kümesi farklı olsa bile UTF-8 kullanılır. Böylece Öğrenci harçlığı gibi açıklamalar bozulmadan dosyaya yazılır.

**S: Kayıt numarası sınırı var mı?**
C: id int aralığındadır. Sayaç Integer.MAX_VALUE değerine ulaşırsa yeni kayıt IllegalArgumentException ile reddedilir. Negatif numara üretilmez.

**S: Kalıtım zinciri nasıl?**
C: Islem soyut üst sınıf. Gelir ve Gider Islem'den türer. SabitGider Gider'den türer. Yani üç seviyeli bir zincir var: Islem → Gider → SabitGider.

**S: super çağrısı nerede?**
C: Gelir, Gider ve SabitGider kurucularında. SabitGider super ile Gider'e, Gider de super ile Islem'e ortak alanları devreder.

**S: Hangi metotlar override ediliyor?**
C: butceEtkisi, tip, toString ve ekAlan. SabitGider tip, ekAlan ve toString'i Gider'den farklı yazar. Dosya satırını Islem.dosyaSatiri üretir, alt sınıflar ekAlan ile kendi alanını ekler.

**S: toString neden önemli?**
C: Listeleme `islemler.forEach(System.out::println)` ile yapılıyor. Her nesne kendi satırını toString ile üretir.

**S: Soyut sınıf hangisi, soyut metotlar hangileri?**
C: Islem soyut sınıf. İki soyut metodu var: butceEtkisi ve tip. Gövdeleri yok, alt sınıflar doldurur.

**S: Islem'den nesne üretilebilir mi?**
C: Hayır, soyut sınıf olduğu için derleyici izin vermez. Listede Islem tipinde referans tutulur, nesneler alt sınıflardan üretilir.

**S: Üst tipten liste nerede?**
C: ButceService içindeki `ArrayList<Islem> islemler`. Gelir, Gider ve SabitGider bu listede birlikte durur.

**S: Çok biçimliliği nerede görüyoruz?**
C: toplamGelir, toplamGider, tipAnalizi ve raporlarda. Aynı `i.butceEtkisi()` çağrısı Gelir'de artı, Gider'de eksi döner.

**S: SabitGider neden Gider'den türüyor?**
C: Sabit gider bir gider çeşidi. Ödeme yöntemini Gider'den devralıyor, üstüne ödeme gününü ekliyor. Bu üç seviyeli kalıtımı gösteriyor.

**S: Sabit giderin ödeme günü neden tarihten alınıyor?**
C: Tarih ile günün çelişmemesi için. Menüde SabitGider oluşturulurken gün tarihteki günden türetilir. Kurucu da günün 1-31 arasında ve tarihle aynı olduğunu doğrular. Dosyadan yüklenen satırda çelişki varsa satır atlanır.

**S: Gider'de zorunluMu alanı yok mu?**
C: Kısa sürümde kaldırıldı. Kullanılmayan alan kodu uzatıyordu. Gider artık açıklama, tutar, tarih, kategori ve ödeme yöntemi tutar.

**S: Kategori'de neden sayaç yok?**
C: Kategori numarası hiçbir yerde kullanılmıyordu. Kaldırıldı, kategori adı ve tipi kaldı.

## Arayüz, Comparable, Comparator

**S: Raporlanabilir arayüzü ne yapıyor?**
C: `String raporSatiri()` metodunu tanımlar. Islem bu metodu gerçekleştirir, aylık rapor listeyi `Raporlanabilir::raporSatiri` ile satırlara çevirir.

**S: Comparable nasıl kullanılıyor?**
C: Islem `Comparable<Islem>` uygular. compareTo tarihe göre sıralar, `islemler.stream().sorted()` bu sıralamayı kullanır.

**S: compareTo tarihi nasıl karşılaştırıyor?**
C: Tarih LocalDate olarak tutulur, compareTo önce tarihi doğal sırasıyla karşılaştırır. Eşitlikte numara karşılaştırılır.

**S: Comparator nerede?**
C: sirala metodunda tutara göre sıralamada: `Comparator.comparingDouble(Islem::getTutar).reversed()`.

**S: Neden iki sıralama yöntemi var?**
C: Tarih sırası nesnenin doğal sırası, Comparable ile. Tutar sırası dışarıdan verilen bir ölçüt, Comparator ile. İkisi farklı kavramlar.

**S: Sıralama asıl listeyi değiştiriyor mu?**
C: Hayır. Stream yeni bir ArrayList döndürür, asıl liste ekleme sırasında kalır.

**S: compareTo sözleşmesi ne?**
C: Küçükse negatif, eşitse sıfır, büyükse pozitif döner. Aynı tarihte numara sıralamayı kesinleştirir.

## İstisnalar

**S: Kaç özel istisna var?**
C: İki: GecersizTutarException ve KayitBulunamadiException. İkisi de Exception'dan türer, mesaj taşır.

**S: Neden RuntimeException değil de Exception?**
C: Checked exception, yakalamayı derleyici zorunlu tutar. setTutar ve islemSil çağıran herkes try-catch yazmak zorunda kalır, hata gözden kaçmaz.

**S: GecersizTutarException nerede fırlatılıyor?**
C: Islem.setTutar içinde, tutar sıfır, eksi veya sonsuz olduğunda.

**S: KayitBulunamadiException nerede fırlatılıyor?**
C: ButceService.islemSil içinde, numara listede yoksa. Mesaj: "kayit bulunamadi: #99".

**S: Hatalı tutar girilince ne oluyor?**
C: Main.ekle içindeki catch yakalar, "Hata: tutar sifir veya eksi olamaz. Kayit eklenmedi." yazar, kayıt eklenmez, menüye dönülür.

**S: Tutar abc girilirse ne oluyor?**
C: tutarCoz Double.parseDouble çağırır, NumberFormatException fırlatır, ayrı catch "Hata: tutar sayi olmali. Kayit eklenmedi." yazar.

**S: 1.500 yazılınca kaç TL kaydedilir?**
C: 1500 TL. tutarCoz metinde virgül yoksa ve metin ilk grubu sıfırla başlamayan nokta ile üç haneli gruplara uyuyorsa noktaları binlik ayırıcı sayıp siler. Böylece 1.500 1500 TL, 0.500 ise 0,5 TL olur. 1.500,50 gibi virgüllü yazımda noktalar silinir, virgül ondalık ayırıcı olur, sonuç 1500,50 TL kaydedilir.

**S: Menüden sabit gider nasıl eklenir?**
C: Gider eklemede ödeme yönteminden sonra "Sabit gider mi? (e/h)" sorusu gelir. e denirse SabitGider nesnesi oluşturulur, ödeme günü tarihten alınır. h denirse normal Gider eklenir.

**S: Tutar Infinity girilirse ne oluyor?**
C: setTutar Double.isFinite kontrolüyle reddeder, "Hata: tutar sifir veya eksi olamaz. Kayit eklenmedi." yazar ve kayıt eklenmez.

**S: Boş kaynak veya ödeme girilirse ne oluyor?**
C: Gelir kurucusu kaynak boşsa, Gider kurucusu ödeme yöntemi boşsa IllegalArgumentException fırlatır. Main.ekle yakalar, "Hata: kaynak bos olamaz. Kayit eklenmedi." veya "Hata: odeme yontemi bos olamaz. Kayit eklenmedi." yazar.

**S: Dosyadaki kategori satırı bozuksa ne oluyor?**
C: Kategori.setAd boş adı, setTip geçersiz tipi kabul etmez ve IllegalArgumentException fırlatır. yukle bu satırı bozuk sayar ve atlar. Sabit giderde ödeme günü 1-31 dışındaysa veya tarihteki günle aynı değilse o satır da atlanır.

**S: Tarih hatası nasıl yakalanıyor?**
C: setTarih IllegalArgumentException fırlatır. Main.ekle bunu GecersizTutarException ile aynı catch'te yakalar ve mesajı yazar.

**S: Kategori türü yanlışsa ne oluyor?**
C: Main.ekle kategori bulunamazsa "Hata: kategori bulunamadi. Kayit eklenmedi." yazar ve return ile çıkar. Tür uyuşmazlığını servisteki islemEkle denetler, "Hata: kategori turu islem turune uygun degil. Kayit eklenmedi." mesajı yazılır.

**S: Silme numarası sayı değilse ne oluyor?**
C: Integer.parseInt NumberFormatException fırlatır, Main döngüsündeki catch "Hata: sayi girin." yazar.

**S: Dosya okunamazsa ne oluyor?**
C: yukle IOException'ı yakalar, "Uyari: dosya okunamadi." yazar ve true döner. kaydet yazamazsa "Uyari: dosyaya yazilamadi." yazar ve false döndürür. Main buna göre "Kayitlar dosyaya kaydedilemedi. Program kapatiliyor." mesajını yazar.

**S: Bozuk satır varsa ne oluyor?**
C: yukle her satırı ayrı try-catch içinde işler. Bozuk satır atlanır, diğer satırlar yüklenir ve ekrana "Uyari: N satir okunamadi, atlandi." yazılır.

**S: Program hiç çöküyor mu?**
C: Hatalı girişlerde çökmüyor. Dosya yoksa, bozuk satır varsa, sayı olmayan girişte ve olmayan kayıtta kullanıcıya mesaj yazıp devam ediyor.

## Koleksiyonlar

**S: ArrayList nerede kullanılıyor?**
C: ButceService.islemler bütün kayıtları tutar. sirala, aylikRapor ve kaydet geçici ArrayList üretir.

**S: HashMap nerede kullanılıyor?**
C: kategoriler kategorileri ad anahtarıyla tutar. kategoriOzeti de kategori adına göre toplamları HashMap<String, Double> olarak döndürür.

**S: Kategori araması nasıl çalışıyor?**
C: kategoriEkle ve kategoriBul aynı `anahtar` metodunu kullanır. anahtar adı trim eder, büyük İ ve küçük ı harflerini i'ye çevirir, sonra Locale.ROOT ile küçük harfe çevirir. kategoriBul null gelirse null döner. Böylece KIRA, KİRA ve kıra aynı kategoriyi bulur.

**S: Neden HashMap, neden liste değil?**
C: Kategori araması çok sık yapılıyor. HashMap.get tek adımda bulur, listede döngü gerekirdi.

**S: islemSil nasıl çalışıyor?**
C: for-each ile numarası eşleşen kaydı bulur, remove ile siler ve return ile çıkar. Bulamazsa KayitBulunamadiException fırlatır.

**S: Silme sırasında ConcurrentModificationException olmaz mı?**
C: for-each içinde remove çağrılıyor ama hemen return ile döngüden çıkılıyor. Bu yüzden sonraki adım olmuyor, hata oluşmuyor.

**S: Kayıt numaraları silindikten sonra değişir mi?**
C: Hayır. Her kaydın numarası dosyaya id alanıyla yazılır ve açılışta korunur. Sayaç en büyük numaradan devam eder, silinen numara tekrar kullanılmaz.

**S: HashMap sırası neden farklı görünüyor?**
C: HashMap elemanları anahtarın hash değerine göre tutar, ekleme sırasını korumaz. Kategoriler listelenirken bu yüzden farklı sıra görünebilir. Önemli olan içerik.

## Dosya işlemleri

**S: Dosya biçimi nasıl?**
C: Satır başına bir kayıt, alanlar dikey çizgiyle ayrılır. K satırı kategori: K|ad|tip. I satırı işlem: I|id|tür|açıklama|tutar|tarih|kategori|ek. Sabit giderde ek alan ödeme yöntemi ve ödeme günüdür. Kayıt numarası id alanında saklanır.

**S: Dosya nerede?**
C: data/islemler.txt. Yol ButceService içinde DOSYA sabitinde.

**S: Dosya yoksa ne oluyor?**
C: yukle false döner. Main "Veri dosyasi bulunamadi, ornek veriler yuklendi." yazar ve ornekVerileriYukle ile 5 kategori, 6 kayıt ekler. Program çalışmaya devam eder.

**S: Kayıtlar ne zaman dosyaya yazılıyor?**
C: Çıkışta, 0 seçilince kaydet çağrılır. Girdi akışı biterse de döngü sonunda kaydet çağrılır.

**S: Neden her eklemede kaydetmiyorsun?**
C: Küçük veri için çıkışta tek yazma yeterli. Her eklemede yazmak dosya girişini artırır, kısa kod için tek noktada toplamak daha sade.

**S: Açıklama, kaynak veya ödemede dikey çizgi olursa ne oluyor?**
C: dosyaSatiri içindeki temizle metodu `replace("|", " ")` ile dikey çizgiyi boşluğa çevirir, böylece alan sayısı bozulmaz. Bu temizlik açıklama, kaynak ve ödeme yöntemi için ayrı ayrı uygulanır.

**S: Tutar dosyada nasıl yazılıyor?**
C: Double.toString ile nokta ayırıcı kullanılarak yazılır. Ekranda Islem.paraYaz Locale.ROOT ile iki basamaklı gösterir.

**S: Dosya UTF-8 mi?**
C: Evet. Files.readAllLines ve Files.write varsayılan UTF-8 kullanır. Kaynak dosyalar ASCII, belgeler Türkçe karakterli.

**S: Dosyayı başka programla bozarsak ne olur?**
C: Bozuk satır atlanır, kalan satırlar yüklenir ve atlanan satır sayısı uyarı olarak yazılır. Kategorisi bulunmayan veya kategori türü uymayan işlem satırı da atlanır.

**S: Dosyada UTF-8 BOM varsa veya kategori satırı kayıttan sonra geliyorsa ne olur?**
C: yukle ilk satırdaki BOM işaretini atar. Önce bütün K satırlarını, sonra bütün I satırlarını okur, böylece kategori satırı kayıttan sonra gelse de kayıt yüklenir.

**S: Dosyada hiç kategori yoksa ne olur?**
C: Main kategoriYokMu kontrolüyle örnek verileri yükler ve "Kategori bulunamadi, ornek veriler yuklendi." yazar. Böylece yeni kayıt eklenebilir.

## Lambda ve Stream

**S: Stream nerede kullanılıyor?**
C: toplamGelir, toplamGider, sonAy, aylikGider, tipAnalizi, sirala, kategoriOzeti ve aylikRapor metotlarında.

**S: Yönerge kaç Stream işlemi istiyor?**
C: En az iki. Bende sekiz metotta filter, map, mapToDouble, sorted, sum, count, max, collect, groupingBy, summingDouble kullanılıyor.

**S: Lambda örneği ver.**
C: `i -> i.butceEtkisi() > 0` ve `i -> -i.butceEtkisi()`.

**S: Metot referansı nerede?**
C: `Islem::butceEtkisi`, `Islem::getTutar`, `Raporlanabilir::raporSatiri`, `System.out::println`.

**S: sonAy nasıl çalışıyor?**
C: Her kaydın ayını YearMonth olarak alır, max ile en büyüğünü bulur, sonucu MM.yyyy biçiminde yazar. Kayıt yoksa orElse ile 11.2026 döner. Böylece Aralık 2025 ile Ocak 2026 doğru sıralanır.

**S: aylikGider nasıl çalışıyor?**
C: Ayı eşleşen ve bütçe etkisi eksi olan kayıtları süzer, eksi işaretini çevirip toplar.

**S: kategoriOzeti nasıl çalışıyor?**
C: groupingBy ile kategori adına göre gruplar, summingDouble ile tutarları toplar, sonucu HashMap olarak döndürür.

**S: aylikRapor nasıl çalışıyor?**
C: Ayı ayCoz ile YearMonth değerine çevirir, ayı eşleşen kayıtları süzer, tarihe göre sıralar, Raporlanabilir::raporSatiri ile metne çevirir ve ArrayList'e toplar.

**S: Stream'de hata olursa ne olur?**
C: Kayıtlar doğrulanmış olduğu için kategori veya tarih null olmaz. Yine de bozuk dosya satırı yukle sırasında atlanır.

## Menü, çalışma, test

**S: Menüde hangi seçenekler var?**
C: 1 listele, 2 özet, 3 tür analizi, 4 gelir ekle, 5 gider ekle, 6 sil, 7 sırala, 8 raporlar, 0 çıkış.

**S: Ay seçimi neden yok?**
C: Özet, kayıtlardaki en son ayı sonAy ile otomatik bulur. Aylık rapor ayı kullanıcıdan ister. Ayrı bir ay seçme adımı gereksizdi.

**S: Tutar aralığı raporu neden yok?**
C: Yönerge istemiyor. Kategori özeti ve aylık rapor iki rapor olarak yeterli.

**S: 7 sırala nasıl çalışıyor?**
C: 1 girilirse tarihe göre, 2 girilirse tutara göre büyükten küçüğe sıralar. Başka değerde "Gecersiz secim." yazar, listeyi sıralamaz.

**S: 8 raporlar nasıl çalışıyor?**
C: 1 kategori özetini, 2 aylık raporu açar. Aylık raporda ay MM.yyyy biçiminde istenir. ayCoz ayı YearMonth olarak STRICT doğrular, geçersiz ayda hata yazar.

**S: 0 çıkışta ne oluyor?**
C: kaydet çağrılır. Yazma başarılıysa "Kayitlar dosyaya kaydedildi. Program kapatiliyor." yazılır. Yazma başarısızsa "Kayitlar dosyaya kaydedilemedi. Program kapatiliyor." yazılır ve program yine sonlanır.

**S: Geçersiz menü seçiminde ne oluyor?**
C: "Gecersiz secim. Menudeki bir numarayi girin." yazılır, menü yeniden gösterilir.

**S: switch neden ok işaretli?**
C: Java 17 switch ifadesi. Kod kısa ve okunur oluyor, break yazmak gerekmiyor.

**S: Programı nasıl test ettin?**
C: 14 konsol oturumu kaydettim: listeleme, özet, tür analizi, gelir ve gider ekleme, abc tutar, 0 tutar, yanlış kategori, 31.02.2026 tarihi, silme, olmayan kayıt, sayı olmayan numara, iki sıralama, iki rapor, dosya yok, geçersiz seçim ve sabit gider ekleme. Kayıtlar Kod/konsol-kayitlari klasöründe. Ayrıca her menü seçeneği, hatalı giriş, bozuk dosya, silme, sıralama, rapor ve yıl geçişi için 64 kullanıcı senaryosu ve 19 JUnit testi çalıştırdım.

**S: JUnit testi yazdın mı?**
C: Evet. test/ButceServiceTest.java dosyasında 19 JUnit 5 testi var; dosya kaydetme, yeniden yükleme, bozuk satır ve değiştirilemez liste testleri de bunlara dâhil. Tutar ve tarih doğrulaması, kategori türü, butceEtkisi, sabit gider günü, tür uyumu, silme, toplamlar, sonAy, aylık rapor, kategori özeti, dosya satırı ve kalıcı id kurallarını sınar. 19 testin tamamı geçti. Test kütüphanesi yalnızca test içindir, uygulama çalışırken kullanılmaz.

**S: Dosya yok senaryosunu nasıl denedin?**
C: data/islemler.txt dosyasını sildim, programı açtım. "Veri dosyasi bulunamadi, ornek veriler yuklendi." mesajıyla 6 kayıt geldi, çıkışta dosya yeniden oluştu.

**S: 31.02.2026 tarihini denedin mi?**
C: Evet, h.txt kaydında. "Hata: tarih gg.aa.yyyy biciminde olmali. Kayit eklenmedi." mesajı görünüyor.

**S: Ekran görüntüleri gerçek mi?**
C: Evet, konsol_kaydet.py programı gerçekten çalıştırıp çıktıyı kaydediyor. Ekran görüntüleri bu kayıtlardan üretiliyor.

**S: Örnek veriler nereden geliyor?**
C: Dosya yoksa Main.ornekVerileriYukle 5 kategori ve 6 kayıt ekler. Başlangıç bakiyesi 5.000 TL, aylık limit 25.000 TL.

**S: Özet sayıları doğru mu?**
C: Gelir 38.000, gider 16.180, net 26.820. Başlangıç 5.000 ile birlikte net bakiye 5.000 + 38.000 - 16.180 = 26.820. Son ay 11.2026 gideri 16.180, limit 25.000, sınır aşılmadı.

**S: Limit aşılırsa ne oluyor?**
C: butceOzeti "Sinir asildi" yazar. ButceHesabi.limitAsildiMi gider toplamını aylık limitle karşılaştırır.

**S: Net bakiye eksi olursa özet ne yazar?**
C: butceOzeti net değerin işaretini ayrıca yazar, örneğin -5000.00 TL. paraYaz mutlak değeri biçimler, işareti çağıran ekler.

**S: Aylık raporda o ay kayıt yoksa ne olur?**
C: Main.rapor geçerli ayda kayıt yoksa "Bu ayda kayit yok." yazar. Ay MM.yyyy biçiminde değilse, örneğin 13.2026 girilirse "Hata: ay MM.yyyy biciminde olmali." yazar.

**S: Tür analizi sayıları ne?**
C: 6 kayıtta Gelir 2, Gider 2, Sabit gider 2, toplam 6. SabitGider önce sayıldığı için Gider sayısına eklenmez.

## Süreç, belgeler, yapay zekâ

**S: Kodu nasıl bu kadar okunur yazdın?**
C: Kısa metotlar, satır başına tek işlem, anlamlı adlar, her metotta Javadoc açıklaması, Java 17 switch ve kullanılmayan alanların kaldırılması. Dosya işlemleri ayrı sınıf yerine ButceService içinde. Son sürümde satırlar tek işlem yapacak şekilde açıldı, Javadoc eklendi, toplam 881 satır oldu.

**S: Kodun uzaması kaliteyi düşürmedi mi?**
C: Düşürmedi. Satırlar tek işlem yapacak şekilde açıldı, her metoda Javadoc yazıldı, 668 satır çalışan kod var. Her sınıfın tek sorumluluğu var, iş mantığı Main'de değil, doğrulamalar yerinde.

**S: Yapay zekâ kullandın mı?**
C: Evet, destek aldım. ChatGPT fikir ve ilk taslak için, Freebuff kodlama asistanı düzenleme, test ve belge üretimi için, Claude teslim öncesi bağımsız inceleme için kullanıldı. Hangi aracın hangi bölümde kullanıldığı raporun 9.1 bölümünde yazıyor. Kodun savunması bana ait.

**S: Kodu ezberledin mi?**
C: Ezberlemedim. Sınıfların görevini, önemli metotları ve tasarım kararlarını açıklayabilirim. Sunumda kodu açıklamaya hazırım.

**S: Javadoc var mı?**
C: Evet, Kod/javadoc klasöründe index.html tarayıcıda açılır. Sınıf ve metot açıklamaları kaynak dosyalardaki Javadoc yorumlarından üretildi, metot imzaları da belgede listelenir.

**S: Git deposu var mı?**
C: Evet, herkese açık depo: github.com/turuncuzebra/blg205-butce-takip.

**S: UML diyagramı nerede?**
C: Pakette UML.png ve UML.pdf dosyalarında. Proje klasöründe UML/UML_Sinif_Diyagrami.png ve .pdf olarak durur. 11 dosya, 4 paket, kalıtım, arayüz uygulama, ilişkilendirme ve bağımlılık okları var.

**S: Rapor kaç sayfa?**
C: 19 sayfa: kapak, 15 içerik sayfası, Ek A UML ve Ek B konsol çıktıları. İçerik 8-15 sayfa kuralına uygun. Tablolar, kod ve konsol blokları dahil tüm metin 11-12 punto ve 1,15 satır aralığındadır.

**S: Sunum kaç slayt?**
C: 10 slayt, 16:9. Yönerge en fazla 10 slayt istiyor.

**S: Demo videosu var mı?**
C: Hocanın sınıf grubundaki yazılı duyurusuna göre demo videosu istenmiyor. Sunum sözlü yapılacak.

**S: Projeyi çalıştırmak için ne gerekiyor?**
C: JDK 17 veya üzeri. Teslim ZIP'inde src ve data klasörlerinin bulunduğu kökte `javac -encoding UTF-8 -d build src/model/*.java src/exception/*.java src/service/*.java src/app/*.java`, sonra `java -cp build app.Main`. Depoda aynı komut Kod klasöründe çalışır. README.txt içinde de var.

**S: Kodu değiştirmek istesem nereden başlarım?**
C: Yeni bir işlem türü için Islem'den türetip butceEtkisi ve tip metotlarını yazmak yeterli. Yeni rapor için ButceService'e Stream metodu eklenir, Main'deki rapor menüsüne bağlanır.

**S: En çok zorlandığın yer neresiydi?**
C: Kodu 1441 satırdan sadeleştirirken işlevlerden ödün vermemek. Son sürümde satırları okunur hale getirip 881 satıra çıkardım, her metoda Javadoc yazdım. Hangi sınıfın gerçekten gerekli olduğunu ayırmak zaman aldı.

**S: Bu projeden ne öğrendin?**
C: Sade tasarımın sunumda ne kadar önemli olduğunu, soyut sınıf ve arayüzün listeyi nasıl tek tipe indirdiğini, istisnaların akışı nasıl güvenli tuttuğunu öğrendim.

**S: Sabit gider her ay otomatik kayıt oluşturuyor mu?**

C: Hayır. SabitGider türü tanımlanır ve ödeme günü kayıtta saklanır, ancak her ay için otomatik gider kaydı üretilmez. Kullanıcı her ay gideri yeniden ekler. Bu sınır raporda ve sunumda açıkça belirtilmiştir.
