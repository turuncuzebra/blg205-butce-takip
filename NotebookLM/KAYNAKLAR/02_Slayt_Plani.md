# Slayt Planı (10 slayt)

Bu plan, teslim edilecek `Sunum.pptx` dosyasının birebir içeriğidir. Slayt sırası ve başlıklar korunmalıdır. Her slaytta en fazla 5 kısa madde olur.

## Slayt 1 — Kapak

- Üst etiket: BLG205 · DÖNEM PROJESİ
- Başlık: Kişisel Gelir Gider ve Bütçe Takip Sistemi
- Alt yazı: Menü tabanlı, verisini metin dosyasında saklayan, saf Java ile yazılmış bütçe takip uygulaması.
- Cengiz Kılıç · 251205027
- Yapay Zekâ ve Makine Öğrenmesi
- 18 Aralık 2026
- Görsel: ekran1.png, alt yazı "Gerçek çalışma çıktısı: menü ve altı örnek kayıt"
- Çalışma dosyasındaki Kod satırı: `Kod/src/ → 11 dosya · data/islemler.txt → 6 örnek kayıt`

## Slayt 2 — Problem ve kapsam

Problem:
- Gelir ve gider notları defter, mesaj ve banka uygulaması arasında dağınık.
- Ay sonunda net durum ve hangi kategoride ne kadar harcandığı belirsiz.
- Aylık limit aşıldığında bunu zamanında gösteren bir araç yok.

Çözüm:
- Tek menüden gelir ve gider kaydı, anlık liste ve özet.
- Kayıtlar data/islemler.txt dosyasında kalıcı, açılışta geri yüklenir.
- Kategori özeti, aylık rapor ve limit uyarısı.

Kimler kullanır:
- Burs ve aile desteğiyle geçinen öğrenci
- Maaş ve ek gelirle geçinen çalışan
- Kira, fatura gibi sabit giderleri takip eden kişi

Kapsam:
- 10 işlev: ekle, listele, sil, sırala, özet, analiz, 2 rapor, dosya
- 11 dosya (10 sınıf, 1 arayüz), 4 paket, 881 satır
- Harici kütüphane yok, veritabanı yok
- Tek kullanıcı, konsol arayüz, Türk lirası

Alt not: Veri tek dosyada: data/islemler.txt · derleme ve çalıştırma README.txt içinde

Çalışma dosyasındaki Kod satırı: `app/Main.java → ornekVerileriYukle, ekle, rapor · service/ButceService.java → butceOzeti, yukle, kaydet · model/ButceHesabi.java → limitAsildiMi`

## Slayt 3 — Sınıf tasarımı: 11 dosya, 4 paket

Paket diyagramı (kutular ve oklar):
- app · Main: menü, okuma, try-catch
- service · ButceService: hesaplama, listeler, raporlar
- data/islemler.txt: ButceService içinde, yukle / kaydet
- model (7 dosya): Islem (soyut), Gelir, Gider, SabitGider, Kategori, ButceHesabi, Raporlanabilir
- exception (2 dosya): GecersizTutarException, KayitBulunamadiException

Katmanlar:
- app → service → model
- service → data (yukle, kaydet)
- model → exception

Vurgu: Hesaplama, listeleme ve raporlar ButceService içinde. Doğrulama model sınıflarında, Main yalnızca menü ve girdide.

UML notu: UML diyagramı UML.pdf (A3 yatay), sınıflar, alanlar, erişim belirleyicileri, kalıtım, arayüz uygulama, ilişkilendirme.

Alt not: Yönerge kuralı: iş mantığını main metodunda toplayan projeler tasarım puanı alamaz.

Çalışma dosyasındaki Kod satırı: `src/ → app/Main.java, service/ButceService.java, model/ (7 dosya), exception/ (2 dosya)`

## Slayt 4 — Kapsülleme, kalıtım ve soyut sınıf

Kalıtım şeması:
- Islem (soyut): butceEtkisi() ve tip() soyut
- Gelir: + tutar
- Gider: - tutar
- SabitGider: gun, Gider'den türer

Maddeler:
- Tüm alanlar private, erişim getter ve setter ile.
- Setter doğrular, geçersiz tutarda istisna fırlatır.
- static sayaç her yeni kayda otomatik #id verir, numara yalnızca başarılı eklemede verilir ve dosyada saklanır.

Kod parçası (kısaltılmış):
```java
public abstract class Islem implements Comparable<Islem>, Raporlanabilir {
    private double tutar;                   // private alan
    public abstract double butceEtkisi();   // govdesi yok
    public abstract String tip();
}
public class Gelir extends Islem {          // model/Gelir.java
    @Override public double butceEtkisi() { return getTutar(); }
}
public class Gider extends Islem {          // model/Gider.java
    @Override public double butceEtkisi() { return -getTutar(); }
}
public class SabitGider extends Gider {     // uc seviye kalitim
    @Override public String tip() { return "Sabit Gider"; }
}
```

Alt not: super(...) ortak alanları üst sınıftan doldurur · toString ve tip alt sınıflarda ezilir · geçersiz tutarda sayaç artmaz

Çalışma dosyasındaki Kod satırı: `model/Islem.java → alanlar, setTutar, sayac, butceEtkisi, tip · model/Gelir.java, Gider.java, SabitGider.java → super, @Override, toString`

## Slayt 5 — Çok biçimlilik, arayüz ve sıralama

Kutular:
- Raporlanabilir «interface», raporSatiri() : String
- Comparable<Islem> «interface», compareTo(diger) : int
- Islem (soyut), iki arayüzü de uygular

Aynı çağrı, farklı davranış:
- Gelir +32000,00 TL · Gider -2450,00 TL
- Sabit Gider -12500,00 TL
- Çağrılan metot nesnenin gerçek türünde çalışır.

Kod parçası:
```java
// liste ust tipten: ArrayList<Islem>
private ArrayList<Islem> islemler = new ArrayList<>();

// cok bicimlilik: ayni cagri, farkli sonuc
islem.butceEtkisi();   // Gelir +, Gider -

// Comparable: tarih, sonra id
islemler.stream().sorted()

// Comparator: tutar, buyukten kucuge
islemler.stream().sorted(
    Comparator.comparingDouble(
        Islem::getTutar).reversed())

// Raporlanabilir: satiri nesne uretir
.map(Raporlanabilir::raporSatiri)
```

Alt not: compareTo sözleşmesi: küçükse negatif, eşitse sıfır, büyükse pozitif döner.

Çalışma dosyasındaki Kod satırı: `model/Islem.java → implements, compareTo, raporSatiri · service/ButceService.java → sirala, aylikRapor`

## Slayt 6 — İstisna yönetimi: iki özel istisna

Akış:
- Kullanıcı girişi → Main.ekle: try { new Gelir(...) } → Islem.setTutar → throw → Main: catch → mesaj
- islemSil(id): throw → catch → kayıt bulunamadı

İki kutu:
- GecersizTutarException: tutar sıfır veya eksi olamaz.
- KayitBulunamadiException: kayıt bulunamadı: #99

Kod parçası:
```java
try {
    double tutar = tutarCoz(tutarMetni);
    if (kategori == null) {
        System.out.println("Hata: kategori bulunamadi. Kayit eklenmedi.");
        return;
    }
    Islem islem;
    if (gelirMi) {
        islem = new Gelir(aciklama, tutar, tarih, kategori, ekBilgi);
    } else if (sabitMi) {
        islem = new SabitGider(aciklama, tutar, tarih, kategori, ekBilgi);
    } else {
        islem = new Gider(aciklama, tutar, tarih, kategori, ekBilgi);
    }
    servis.islemEkle(islem);
    System.out.println("Kayit eklendi. Numara: #" + islem.getId());
} catch (NumberFormatException e) {
    System.out.println("Hata: tutar sayi olmali. Kayit eklenmedi.");
} catch (GecersizTutarException | IllegalArgumentException e) {
    System.out.println("Hata: " + e.getMessage() + " Kayit eklenmedi.");
}
```

Alt not: Checked exception: yakalamayı derleyici zorunlu tutar. Program çökmez, kayıt eklenmez, menüye dönülür.

Çalışma dosyasındaki Kod satırı: `exception/ → GecersizTutarException, KayitBulunamadiException · model/Islem.java → setTutar, setTarih · app/Main.java → ekle, sil · service/ButceService.java → islemSil`

## Slayt 7 — Koleksiyonlar: ArrayList ve HashMap

ArrayList:
- ArrayList<Islem> islemler: bütün kayıtlar
- islemEkle: add, islemSil: for-each + remove
- Kapasite alanı yok, liste kendini büyütür

HashMap:
- HashMap<String, Kategori> kategoriler
- kategoriBul("maas") tek adımda kategoriyi bulur
- Anahtar küçük harf: Maas, MAAS, KİRA aynı kapıya çıkar
- kategoriOzeti() HashMap<String, Double> döndürür

Kod parçası:
```java
private ArrayList<Islem> islemler = new ArrayList<>();
private HashMap<String, Kategori> kategoriler = new HashMap<>();

private String anahtar(String ad) {
    return ad.trim().replace('\u0130', 'i').replace('\u0131', 'i').toLowerCase(Locale.ROOT);
}

public Kategori kategoriBul(String ad) {
    if (ad == null) return null;
    return kategoriler.get(anahtar(ad));
}
```

Alt not: Kategori araması HashMap.get ile tek adımda, kayıtlar ArrayList.add ile eklenir

Çalışma dosyasındaki Kod satırı: `service/ButceService.java → islemler, kategoriler, kategoriEkle, kategoriBul, islemSil, kategoriOzeti`

## Slayt 8 — Dosya işlemleri: data/islemler.txt

Dosya örneği:
```
K|Maas|GELIR
K|Kira|GIDER
I|1|Gelir|Proje geliri|32000.0|01.11.2026|Maas|Serbest
I|3|Sabit Gider|Ev kirasi|12500.0|05.11.2026|Kira|Havale|5
I|5|Gider|Market alisverisi|2450.0|12.11.2026|Market|Kredi karti
```

Satır türü: K kategori, I işlem · id dosyada saklanır · alanlar dikey çizgi ile ayrılır · UTF-8

Akış:
- Açılış → yukle()
- Dosya var → satırları oku (K: Kategori, I: Gelir, Gider, SabitGider)
- Dosya yok → mesaj ve örnek veri
- Çıkış → kaydet()

Alt not: Bozuk satır atlanır, sayısı uyarıyla yazılır · açıklama, kaynak ve ödemede dikey çizgi boşluğa çevrilir · BOM atılır · id dosyada saklanır · dosya yoksa program çökmez

Çalışma dosyasındaki Kod satırı: `service/ButceService.java → DOSYA, yukle, kaydet · app/Main.java → ornekVerileriYukle`

## Slayt 9 — Lambda ve Stream

Kod parçası:
```java
public double toplamGelir() {
    return islemler.stream().filter(i -> i.butceEtkisi() > 0)
            .mapToDouble(Islem::butceEtkisi).sum();
}

public ArrayList<String> aylikRapor(String ay) {
    YearMonth ayDegeri = ayCoz(ay);
    return islemler.stream().filter(i -> i.ayDegeri().equals(ayDegeri)).sorted()
            .map(Raporlanabilir::raporSatiri)
            .collect(Collectors.toCollection(ArrayList::new));
}
```

Metot → Stream işlemleri:
- toplamGelir / toplamGider → filter, mapToDouble, sum
- sonAy → map, max, orElse
- aylikGider → filter, mapToDouble, sum
- tipAnalizi → filter, count
- sirala → sorted, Comparator, collect
- kategoriOzeti → collect, groupingBy, summingDouble
- aylikRapor → filter, sorted, map, collect

Alt not: Lambda: i -> i.butceEtkisi() > 0 · metot referansı: Islem::butceEtkisi · en az 2 Stream işlemi şartı fazlasıyla karşılandı

Çalışma dosyasındaki Kod satırı: `service/ButceService.java → toplamGelir, toplamGider, sonAy, aylikGider, tipAnalizi, sirala, kategoriOzeti, aylikRapor · model/Islem.java → butceEtkisi · model/Raporlanabilir.java → raporSatiri`

## Slayt 10 — Demo ve özet

Menü:
1. Listele
2. Özet
3. Tür analizi
4. Gelir ekle
5. Gider ekle
6. Sil
7. Sırala (1 tarih, 2 tutar)
8. Raporlar (1 kategori, 2 aylık)
0. Çıkış (kaydeder)

Canlı demo: altı kayıt yüklü açılır, özet gösterilir, hatalı tutar ve sabit gider denenir, aylık rapor alınır.

Görseller: ekran1.png, ekran2.png, ekran3.png, ekran4.png

Kapanış: Özet: 8 zorunlu gereksinim tamam · 11 dosya, 4 paket, 881 satır · Git + JUnit + Javadoc · Teşekkürler
