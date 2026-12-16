# Proje Özeti (kaynak belge)

## Kimlik

- Ders: BLG205 Nesne Tabanlı Programlamaya Giriş
- Proje: Kişisel Gelir Gider ve Bütçe Takip Sistemi
- Öğrenci: Cengiz Kılıç, 251205027
- Bölüm: Yapay Zekâ ve Makine Öğrenmesi, İstanbul Rumeli Üniversitesi
- Öğretim üyesi: Doç. Dr. Aykut Diker
- Teslim: 18 Aralık 2026 Cuma, saat 17.00, UZEM
- Sunum: 23 Aralık 2026 Çarşamba, Lab B101, 10 dakika sunum ve 5 dakika soru cevap
- Proje türü: bireysel

## Problem ve çözüm

Gelir ve gider notları defter, mesaj ve banka uygulaması arasında dağınıktır. Ay sonunda net durum ve hangi kategoride ne kadar harcandığı belirsizdir. Aylık limit aşıldığında bunu zamanında gösteren bir araç yoktur.

Çözüm: tek menüden çalışan, kayıtları `data/islemler.txt` dosyasında saklayan, saf Java ile yazılmış konsol uygulaması. Harici kütüphane yok, veritabanı yok, tek kullanıcı var, para birimi Türk lirası. Kod 11 dosya, 4 paket ve 877 satırdır. Metotlar kısa Javadoc yorumlarıyla açıklanmıştır.

## Örnek veri ve sayılar

Hesap (`Main` içinde tanımlı): sahip Cengiz Kilic, öğrenci no 251205027, başlangıç bakiyesi 5.000 TL, aylık limit 25.000 TL. Kurucu sırası: `ButceHesabi(sahip, ogrenciNo, baslangicBakiye, aylikLimit)`.

Kategoriler (5): Maas (GELIR), Burs (GELIR), Kira (GIDER), Fatura (GIDER), Market (GIDER).

Kayıtlar (6):

1. #1 Gelir, 01.11.2026, Proje geliri, 32.000 TL, Maas, kaynak Serbest
2. #2 Gelir, 05.11.2026, Burs, 6.000 TL, Burs, kaynak Burs
3. #3 Sabit Gider, 05.11.2026, Ev kirasi, 12.500 TL, Kira, Havale, her ayın 5. günü
4. #4 Sabit Gider, 10.11.2026, Internet faturasi, 650 TL, Fatura, Otomatik odeme, her ayın 10. günü
5. #5 Gider, 12.11.2026, Market alisverisi, 2.450 TL, Market, Kredi karti
6. #6 Gider, 14.11.2026, Java kitabi, 580 TL, Market, Nakit

Bütçe özeti: başlangıç 5.000 TL, toplam gelir 38.000 TL, toplam gider 16.180 TL, net bakiye 26.820 TL (5.000 + 38.000 - 16.180). Son ay 11.2026, bu ay gider 16.180 TL, aylık limit 25.000 TL, limit sınırı aşılmadı.

## Sınıflar ve paketler (11 dosya, 4 paket)

- `app/Main.java` (194 satır): menü, kullanıcı girdisi, try-catch, örnek veriler. İş mantığı burada yok. Konsol girişini Windows konsolunda konsol kodlamasıyla, yönlendirilmiş akışta her zaman UTF-8 ile okur. Metotlar: main, satir, sil, rapor, tutarCoz, ekle, ornekVerileriYukle.
- `service/ButceService.java` (270 satır): hesaplama, listeleme, raporlama ve dosya işlemleri. Ekleme, silme, özet, analiz, sıralama, raporlar, `yukle`, `kaydet`. Tür uyumunu `islemEkle` denetler, atlanan satırı `getAtlananSatir` döndürür.
- `model/Islem.java` (151 satır): soyut üst sınıf. Alanlar: sayac (static), id, aciklama, tutar, tarih (LocalDate), kategori. Doğrulamalı final setter'lar, soyut `butceEtkisi()` ve `tip()`, `compareTo`, `ayDegeri`, `raporSatiri`, `dosyaSatiri`, `ekAlan`, `paraYaz` (static). Otomatik id ilk getId çağrısında atanır, numara yalnızca başarılı eklemede kaydedilir, başarısız ekleme ve bozuk dosya satırı numara tüketmez. Sayaç sınırında yeni kayıt reddedilir.
- `model/Gelir.java` (45 satır): `Islem`'den türer, `butceEtkisi()` artı tutar, ek alan kaynak, dosya satırına `ekAlan` ekler.
- `model/Gider.java` (45 satır): `Islem`'den türer, `butceEtkisi()` eksi tutar, ek alan odeme, dosya satırına `ekAlan` ekler.
- `model/SabitGider.java` (50 satır): `Gider`'den türer, ek alan gun, `tip()` "Sabit Gider". Ödeme gününü tarihten alır, günün tarihle aynı olduğunu doğrular.
- `model/Kategori.java` (47 satır): ad ve tip (GELIR veya GIDER), final `setAd` ve `setTip` doğrulaması, `toString`.
- `model/ButceHesabi.java` (46 satır): sahip, ogrenciNo, baslangicBakiye, aylikLimit, kurucu doğrulaması, `limitAsildiMi`.
- `model/Raporlanabilir.java` (7 satır): arayüz, `raporSatiri() : String`.
- `exception/GecersizTutarException.java` (11 satır): tutar sıfır veya eksi olunca fırlatılır.
- `exception/KayitBulunamadiException.java` (11 satır): silinecek kayıt yoksa fırlatılır.

Kalıtım zinciri üç seviyeli: Islem → Gider → SabitGider. `Islem` ayrıca `Comparable<Islem>` ve `Raporlanabilir` arayüzlerini uygular. Dosya işlemleri ayrı sınıf değildir, `ButceService` içindedir.

## Menü (tek satır)

1. Listele
2. Özet
3. Tür analizi
4. Gelir ekle
5. Gider ekle
6. Sil
7. Sırala (1 tarih, 2 tutar)
8. Raporlar (1 kategori özeti, 2 aylık rapor)
0. Çıkış (kaydeder)

## Dosya biçimi

`data/islemler.txt`, UTF-8, satır başına bir kayıt, alanlar dikey çizgi ile ayrılır.

- `K|ad|tip`: kategori. Örnek: `K|Maas|GELIR`
- `I|id|tür|açıklama|tutar|tarih|kategori|...`: işlem. Gelirde son alan kaynak, giderde ödeme yöntemi, sabit giderde ödeme yöntemi ve ödeme günü.
- Örnek: `I|1|Gelir|Proje geliri|32000.0|01.11.2026|Maas|Serbest`
- Örnek: `I|3|Sabit Gider|Ev kirasi|12500.0|05.11.2026|Kira|Havale|5`

Dosya yoksa program çökmez, mesaj yazar ve örnek verilerle açılır. Bozuk satır atlanır ve atlanan satır sayısı ekrana uyarı olarak yazılır. Kayıt numarası id alanında saklanır, açılışta korunur. Açıklama, kaynak ve ödeme yöntemindeki dikey çizgi kaydederken boşluğa çevrilir. Dosyada ilk satırdaki UTF-8 BOM atılır, önce kategoriler sonra kayıtlar okunur. Dosyada hiç kategori yoksa Main örnek verileri yükler. Bozuk satırın numarası sayaca işlenmez. Kayıtlar çıkışta dosyaya yazılır.

## Sekiz zorunlu gereksinim ve karşılığı

1. Sınıflar ve kapsülleme: 10 sınıf ve 1 arayüz dosyası, tüm alanlar private, doğrulamalı setter'lar, `ButceHesabi` kurucusunda doğrulama, `Islem.sayac` static sayacı, `Islem.paraYaz` static metodu, `ButceService.DOSYA` static sabiti.
2. Kalıtım: Islem → Gider → SabitGider, `super(...)` çağrıları, `@Override` ile `butceEtkisi`, `tip`, `toString` ezmeleri.
3. Soyut sınıf ve çok biçimlilik: `abstract class Islem`, `abstract double butceEtkisi()` ve `abstract String tip()`, `ArrayList<Islem>` üzerinde çok biçimli çağrı.
4. Arayüzler: `Raporlanabilir` ve `Comparable<Islem>`, tutara göre sıralamada `Comparator`.
5. İstisna yönetimi: iki özel istisna, `try-catch` blokları, hatalı girişte program çökmez.
6. Koleksiyonlar: `ArrayList<Islem>` kayıtlar için, `HashMap<String, Kategori>` kategoriler için, `kategoriOzeti` HashMap döndürür. Kategori adları `anahtar` metoduyla küçük harfe çevrilir, Türkçe büyük İ ve küçük ı harfleri de i sayılır, KIRA, KİRA ve kıra aynı kategoriyi bulur.
7. Dosya işlemleri: açılışta `yukle`, çıkışta `kaydet`, dosya yoksa örnek veri, bozuk satır atlama ve atlanan satır uyarısı, kayıt numarasının dosyada saklanması.
8. Lambda ve Stream: `filter`, `map`, `mapToDouble`, `sorted`, `sum`, `count`, `collect`, `max`, `orElse`, `groupingBy`, `summingDouble`.

## Kodda öne çıkan parçalar

```java
public abstract class Islem implements Comparable<Islem>, Raporlanabilir {
    private static int sayac = 0;
    private double tutar;
    public abstract double butceEtkisi();
    public abstract String tip();
    public final void setTutar(double tutar) throws GecersizTutarException {
        if (!(tutar > 0) || !Double.isFinite(tutar)) {
            throw new GecersizTutarException("tutar sifir veya eksi olamaz.");
        }
        this.tutar = tutar;
    }
}

public double toplamGelir() {
    return islemler.stream().filter(i -> i.butceEtkisi() > 0)
            .mapToDouble(Islem::butceEtkisi).sum();
}

public ArrayList<String> aylikRapor(String ay) {
    YearMonth ayDegeri = ayCoz(ay);
    return islemler.stream().filter(i -> i.ayDegeri().equals(ayDegeri)).sorted()
            .map(Raporlanabilir::raporSatiri).collect(Collectors.toCollection(ArrayList::new));
}

public HashMap<String, Double> kategoriOzeti() {
    return islemler.stream().collect(Collectors.groupingBy(
            i -> i.getKategori().getAd(), HashMap::new, Collectors.summingDouble(Islem::getTutar)));
}
```

## Kod hacmi

11 dosya, 4 paket, toplam 877 satır. Bunun 668 satırı çalışan kod, 101 satırı açıklama ve Javadoc, 108 satırı boş satırdır. En uzun iki dosya `service/ButceService.java` (270 satır) ve `app/Main.java` (194 satırdır).

## Ekran görüntüleri (aynı klasörde)

- `ekran1.png`: program açılışı, tek satır menü ve kayıtlı 6 işlem
- `ekran2.png`: bütçe özeti ve işlem türü analizi
- `ekran3.png`: sıfır tutar girildiğinde hata mesajı
- `ekran4.png`: tutara göre sıralı listeleme

## Belgeler

- Rapor 19 sayfa: kapak, 15 içerik sayfası, Ek A UML ve Ek B konsol çıktıları. 9 bölüm. Tüm metin 11-12 punto ve 1,15 satır aralığı.
- UML sınıf diyagramı: 11 dosya, 4 paket, kalıtım ve arayüz okları.
- Sunum: 10 slayt, 16:9.
- Javadoc belgeleri, Git deposu ve 15 JUnit testi var.
- Hocanın sınıf grubundaki yazılı duyurusuna göre demo videosu istenmiyor. Sunum sözlü yapılacak.

## Sunum kuralları

- Toplam 10 slayt, Türkçe, sade cümleler, noktalı virgül kullanılmaz.
- Kod adları ASCII yazılır: Islem, Gelir, Gider, SabitGider, ButceService, GecersizTutarException, KayitBulunamadiException.
- Renk paleti: krem zemin (#FBF9F5), bordo başlık ve vurgu (#8B1A1A), koyu yeşil metin (#243B2B), koyu kod kutusu (#1E1E1E).
- Slayt 10'da canlı demo anlatılır: 6 kayıtla açılış, özet, sıfır tutarlı hatalı giriş, sabit gider ekleme, aylık rapor, çıkışta kaydetme.
