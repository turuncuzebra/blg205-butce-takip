# Kod Tam (11 dosya, 4 paket, 881 satır)

Bu belge, `Kod/src` klasöründeki 11 java dosyasının tamamını içerir. Satır sayısı her dosyanın başlığında yazar.

## app/Main.java (194 satır)

```java
package app;

import java.io.Console;
import java.nio.charset.StandardCharsets;
import java.util.ArrayList;
import java.util.Scanner;
import exception.GecersizTutarException;
import exception.KayitBulunamadiException;
import model.ButceHesabi;
import model.Gelir;
import model.Gider;
import model.Islem;
import model.Kategori;
import model.SabitGider;
import service.ButceService;

/** Main: menu, kullanici girdisi, hata mesajlari ve ornek veriler. */
public class Main {
    /** Yardimci metotlarla kullanilacak sinif uretilmez. */
    private Main() { }

    /** Programi baslatir, kayitlari yukler ve menu dongusunu calistirir. */
    public static void main(String[] args) {
        ButceHesabi hesap = new ButceHesabi("Cengiz Kilic", "251205027", 5000.0, 25000.0);
        ButceService servis = new ButceService(hesap);
        if (servis.yukle()) {
            System.out.println("Kayitlar dosyadan yuklendi: " + servis.getIslemler().size() + " kayit.");
            if (servis.getAtlananSatir() > 0) {
                System.out.println("Uyari: " + servis.getAtlananSatir() + " satir okunamadi, atlandi.");
            }
            if (servis.kategoriYokMu()) {
                ornekVerileriYukle(servis);
                System.out.println("Kategori bulunamadi, ornek veriler yuklendi.");
            }
        } else {
            ornekVerileriYukle(servis);
            System.out.println("Veri dosyasi bulunamadi, ornek veriler yuklendi.");
        }

        Console konsol = System.console();
        Scanner g = konsol != null
                ? new Scanner(System.in, konsol.charset())
                : new Scanner(System.in, StandardCharsets.UTF_8);
        while (true) {
            System.out.print("\n1) Listele 2) Ozet 3) Tur analizi 4) Gelir ekle 5) Gider ekle"
                    + " 6) Sil 7) Sirala 8) Raporlar 0) Cikis\nSeciminiz: ");
            if (!g.hasNextLine()) break;
            String secim = g.nextLine().trim();
            try {
                switch (secim) {
                    case "1" -> servis.tumIslemleriListele();
                    case "2" -> servis.butceOzeti();
                    case "3" -> servis.tipAnalizi();
                    case "4" -> ekle(servis, g, true);
                    case "5" -> ekle(servis, g, false);
                    case "6" -> sil(servis, g);
                    case "7" -> {
                        System.out.print("1) Tarih 2) Tutar: ");
                        String siralaSecim = satir(g);
                        if (siralaSecim.equals("1")) servis.sirala(false).forEach(System.out::println);
                        else if (siralaSecim.equals("2")) servis.sirala(true).forEach(System.out::println);
                        else System.out.println("Gecersiz secim.");
                    }
                    case "8" -> rapor(servis, g);
                    case "0" -> {
                        boolean kaydedildi = servis.kaydet();
                        System.out.println(kaydedildi ? "Kayitlar dosyaya kaydedildi. Program kapatiliyor."
                                : "Kayitlar dosyaya kaydedilemedi. Program kapatiliyor.");
                        return;
                    }
                    default -> System.out.println("Gecersiz secim. Menudeki bir numarayi girin.");
                }
            } catch (NumberFormatException e) {
                System.out.println("Hata: sayi girin.");
            } catch (KayitBulunamadiException e) {
                System.out.println("Hata: " + e.getMessage());
            } catch (IllegalArgumentException e) {
                System.out.println("Hata: " + e.getMessage());
            }
        }
        boolean kaydedildi = servis.kaydet();
        System.out.println("Giris akisi bitti, " + (kaydedildi ? "kayitlar kaydedildi."
                : "kayitlar kaydedilemedi.") + " Program kapatiliyor.");
    }

    /** Kullanici girdisini bosluklardan temizleyerek okur, girdi bittiyse bos metin dondurur. */
    private static String satir(Scanner g) {
        return g.hasNextLine() ? g.nextLine().trim() : "";
    }

    /** Numarasi girilen kaydi siler. */
    private static void sil(ButceService servis, Scanner g) throws KayitBulunamadiException {
        System.out.print("Silinecek numara: ");
        servis.islemSil(Integer.parseInt(satir(g)));
        System.out.println("Kayit silindi.");
    }

    /** Kategori ozeti veya aylik rapor menusunu calistirir. */
    private static void rapor(ButceService servis, Scanner g) {
        System.out.print("1) Kategori ozeti 2) Aylik rapor: ");
        String secim = satir(g);
        if (secim.equals("1")) {
            servis.kategoriOzeti().forEach((ad, toplam) ->
                    System.out.println(ad + ": " + Islem.paraYaz(toplam) + " TL"));
        } else if (secim.equals("2")) {
            System.out.print("Ay (MM.yyyy): ");
            ArrayList<String> satirlar = servis.aylikRapor(satir(g));
            if (satirlar.isEmpty()) System.out.println("Bu ayda kayit yok.");
            else satirlar.forEach(System.out::println);
        } else {
            System.out.println("Gecersiz secim.");
        }
    }

    /** Tutar metnini binlik ayiricidan bagimsiz olarak sayiya cevirir. */
    private static double tutarCoz(String metin) {
        String temiz = metin.trim().replace(" ", "");
        if (temiz.isEmpty()) {
            throw new NumberFormatException();
        }
        if (temiz.contains(",")) {
            temiz = temiz.replace(".", "").replace(",", ".");
        } else if (temiz.matches("[1-9]\\d{0,2}(\\.\\d{3})+")) {
            temiz = temiz.replace(".", "");
        }
        return Double.parseDouble(temiz);
    }

    /** Gelir veya gider ekleme adimlarini yurutur. */
    private static void ekle(ButceService servis, Scanner g, boolean gelirMi) {
        System.out.println(gelirMi ? "--- YENI GELIR ---" : "--- YENI GIDER ---");
        servis.kategorileriListele();
        System.out.print("Aciklama: ");
        String aciklama = satir(g);
        System.out.print("Tutar: ");
        String tutarMetni = satir(g);
        System.out.print("Tarih (gg.aa.yyyy): ");
        String tarih = satir(g);
        System.out.print("Kategori adi: ");
        Kategori kategori = servis.kategoriBul(satir(g));
        System.out.print(gelirMi ? "Kaynak: " : "Odeme yontemi: ");
        String ekBilgi = satir(g);
        boolean sabitMi = false;
        if (!gelirMi) {
            System.out.print("Sabit gider mi? (e/h): ");
            String cevap = satir(g);
            sabitMi = cevap.equalsIgnoreCase("e") || cevap.equalsIgnoreCase("evet");
        }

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
    }

    /** Dosya yoksa kullanilacak ornek kategorileri ve kayitlari yukler. */
    private static void ornekVerileriYukle(ButceService servis) {
        Kategori maas = new Kategori("Maas", "GELIR");
        Kategori burs = new Kategori("Burs", "GELIR");
        Kategori kira = new Kategori("Kira", "GIDER");
        Kategori fatura = new Kategori("Fatura", "GIDER");
        Kategori market = new Kategori("Market", "GIDER");
        for (Kategori k : new Kategori[] {maas, burs, kira, fatura, market}) {
            servis.kategoriEkle(k);
        }
        try {
            servis.islemEkle(new Gelir("Proje geliri", 32000, "01.11.2026", maas, "Serbest"));
            servis.islemEkle(new Gelir("Burs", 6000, "05.11.2026", burs, "Burs"));
            servis.islemEkle(new SabitGider("Ev kirasi", 12500, "05.11.2026", kira, "Havale", 5));
            servis.islemEkle(new SabitGider("Internet faturasi", 650, "10.11.2026", fatura, "Otomatik odeme", 10));
            servis.islemEkle(new Gider("Market alisverisi", 2450, "12.11.2026", market, "Kredi karti"));
            servis.islemEkle(new Gider("Java kitabi", 580, "14.11.2026", market, "Nakit"));
        } catch (GecersizTutarException e) {
            System.out.println("Ornek veri hatasi: " + e.getMessage());
        }
    }
}
```

## exception/GecersizTutarException.java (11 satır)

```java
package exception;

/** GecersizTutarException: tutar sifir, eksi veya sonsuz oldugunda firlatilir. */
public class GecersizTutarException extends Exception {
    private static final long serialVersionUID = 1L;

    /** Istisnayi kullaniciya gosterilecek mesajla olusturur. */
    public GecersizTutarException(String mesaj) {
        super(mesaj);
    }
}
```

## exception/KayitBulunamadiException.java (11 satır)

```java
package exception;

/** KayitBulunamadiException: silinecek numara listede yoksa firlatilir. */
public class KayitBulunamadiException extends Exception {
    private static final long serialVersionUID = 1L;

    /** Istisnayi kullaniciya gosterilecek mesajla olusturur. */
    public KayitBulunamadiException(String mesaj) {
        super(mesaj);
    }
}
```

## model/ButceHesabi.java (46 satır)

```java
package model;

/** ButceHesabi: hesap sahibi, baslangic bakiye ve aylik limit bilgisi. */
public class ButceHesabi {
    private String sahip;
    private String ogrenciNo;
    private double baslangicBakiye;
    private double aylikLimit;

    /** Hesabi dogrulanmis degerlerle olusturur. */
    public ButceHesabi(String sahip, String ogrenciNo, double baslangicBakiye, double aylikLimit) {
        if (sahip == null || sahip.trim().isEmpty()) {
            throw new IllegalArgumentException("hesap sahibi bos olamaz.");
        }
        if (ogrenciNo == null || ogrenciNo.trim().isEmpty()) {
            throw new IllegalArgumentException("ogrenci numarasi bos olamaz.");
        }
        if (baslangicBakiye < 0 || !Double.isFinite(baslangicBakiye)) {
            throw new IllegalArgumentException("baslangic bakiye negatif olamaz.");
        }
        if (!(aylikLimit > 0) || !Double.isFinite(aylikLimit)) {
            throw new IllegalArgumentException("aylik limit sifir veya eksi olamaz.");
        }
        this.sahip = sahip.trim();
        this.ogrenciNo = ogrenciNo.trim();
        this.baslangicBakiye = baslangicBakiye;
        this.aylikLimit = aylikLimit;
    }

    /** Baslangic bakiyesini dondurur. */
    public double getBaslangicBakiye() { return baslangicBakiye; }

    /** Aylik gider limitini dondurur. */
    public double getAylikLimit() { return aylikLimit; }

    /** Giderin aylik limiti asip asmadigini dondurur. */
    public boolean limitAsildiMi(double gider) {
        return gider > aylikLimit;
    }

    /** Hesabi ekran icin okunur metne cevirir. */
    @Override
    public String toString() {
        return sahip + " " + ogrenciNo;
    }
}
```

## model/Gelir.java (45 satır)

```java
package model;

import exception.GecersizTutarException;

/** Gelir: butceye arti yonde etki eden islem. */
public class Gelir extends Islem {
    private String kaynak;

    /** Gelir kaydini olusturur, kaynak bos olamaz. */
    public Gelir(String aciklama, double tutar, String tarih, Kategori kategori, String kaynak)
            throws GecersizTutarException {
        this(aciklama, tutar, tarih, kategori, kaynak, 0);
    }

    /** Dosyadan yuklemede kaydin numarasini da kullanir. */
    public Gelir(String aciklama, double tutar, String tarih, Kategori kategori, String kaynak, int id)
            throws GecersizTutarException {
        super(aciklama, tutar, tarih, kategori, id);
        if (kaynak == null || kaynak.trim().isEmpty()) {
            throw new IllegalArgumentException("kaynak bos olamaz.");
        }
        this.kaynak = kaynak.trim();
    }

    /** Gelirin butceye katkisi tutar kadardir. */
    @Override
    public double butceEtkisi() { return getTutar(); }

    /** Islem turunu dondurur. */
    @Override
    public String tip() { return "Gelir"; }

    /** Gelir kaynagini dondurur. */
    public String getKaynak() { return kaynak; }

    /** Kaynagi dosya satirina ekler. */
    @Override
    protected String ekAlan() { return "|" + temizle(kaynak); }

    /** Geliri ekran icin okunur metne cevirir. */
    @Override
    public String toString() {
        return super.toString() + " | Kaynak: " + kaynak;
    }
}
```

## model/Gider.java (45 satır)

```java
package model;

import exception.GecersizTutarException;

/** Gider: butceye eksi yonde etki eden islem. */
public class Gider extends Islem {
    private String odeme;

    /** Gider kaydini olusturur, odeme yontemi bos olamaz. */
    public Gider(String aciklama, double tutar, String tarih, Kategori kategori, String odeme)
            throws GecersizTutarException {
        this(aciklama, tutar, tarih, kategori, odeme, 0);
    }

    /** Dosyadan yuklemede kaydin numarasini da kullanir. */
    public Gider(String aciklama, double tutar, String tarih, Kategori kategori, String odeme, int id)
            throws GecersizTutarException {
        super(aciklama, tutar, tarih, kategori, id);
        if (odeme == null || odeme.trim().isEmpty()) {
            throw new IllegalArgumentException("odeme yontemi bos olamaz.");
        }
        this.odeme = odeme.trim();
    }

    /** Giderin butceye etkisi tutarin eksisidir. */
    @Override
    public double butceEtkisi() { return -getTutar(); }

    /** Islem turunu dondurur. */
    @Override
    public String tip() { return "Gider"; }

    /** Odeme yontemini dondurur. */
    public String getOdeme() { return odeme; }

    /** Odeme yontemini dosya satirina ekler. */
    @Override
    protected String ekAlan() { return "|" + temizle(odeme); }

    /** Gideri ekran icin okunur metne cevirir. */
    @Override
    public String toString() {
        return super.toString() + " | Odeme: " + odeme;
    }
}
```

## model/Islem.java (151 satır)

```java
package model;

import java.time.LocalDate;
import java.time.YearMonth;
import java.time.format.DateTimeFormatter;
import java.time.format.ResolverStyle;
import java.util.Locale;
import exception.GecersizTutarException;

/** Islem: gelir ve gider kayitlarinin ortak alanlarini tutan soyut ust sinif. */
public abstract class Islem implements Comparable<Islem>, Raporlanabilir {
    private static final DateTimeFormatter BICIM =
            DateTimeFormatter.ofPattern("dd.MM.uuuu").withResolverStyle(ResolverStyle.STRICT);
    private static int sayac = 0;
    private int id;
    private String aciklama;
    private double tutar;
    private LocalDate tarih;
    private Kategori kategori;

    /** Ortak alanlari dogrular, dosyadan gelen numarayi korur. */
    public Islem(String aciklama, double tutar, String tarih, Kategori kategori) throws GecersizTutarException {
        this(aciklama, tutar, tarih, kategori, 0);
    }

    /** Dosyadan yuklenen kaydin numarasini korur. */
    protected Islem(String aciklama, double tutar, String tarih, Kategori kategori, int id)
            throws GecersizTutarException {
        setAciklama(aciklama);
        setTutar(tutar);
        setTarih(tarih);
        if (kategori == null) {
            throw new IllegalArgumentException("kategori bos olamaz.");
        }
        this.kategori = kategori;
        if (id > 0) {
            this.id = id;
        }
    }

    /** Kayit numarasini dondurur, otomatik numara ilk cagrida atanir, sayac guncellenir. */
    public int getId() {
        if (id == 0) {
            if (sayac == Integer.MAX_VALUE) {
                throw new IllegalArgumentException("kayit numarasi siniri asildi.");
            }
            id = ++sayac;
        } else if (id > sayac) {
            sayac = id;
        }
        return id;
    }

    /** Kaydin aciklamasini dondurur. */
    public String getAciklama() { return aciklama; }

    /** Kaydin tutarini dondurur. */
    public double getTutar() { return tutar; }

    /** Kaydin tarihini gg.aa.yyyy biciminde metin olarak dondurur. */
    public String getTarih() { return tarih.format(BICIM); }

    /** Kaydin tarihini LocalDate olarak dondurur. */
    public final LocalDate getTarihDegeri() { return tarih; }

    /** Kaydin kategorisini dondurur. */
    public Kategori getKategori() { return kategori; }

    /** Aciklamayi bos olmayacak sekilde ayarlar. */
    public final void setAciklama(String aciklama) {
        if (aciklama == null || aciklama.trim().isEmpty()) {
            throw new IllegalArgumentException("aciklama bos olamaz.");
        }
        this.aciklama = aciklama.trim();
    }

    /** Tutari sifirdan buyuk ve sonlu olacak sekilde ayarlar. */
    public final void setTutar(double tutar) throws GecersizTutarException {
        if (!(tutar > 0) || !Double.isFinite(tutar)) {
            throw new GecersizTutarException("tutar sifir veya eksi olamaz.");
        }
        this.tutar = tutar;
    }

    /** Tarihi gg.aa.yyyy biciminde, takvimde gecerli olacak sekilde ayarlar. */
    public final void setTarih(String tarih) {
        this.tarih = tarihCoz(tarih);
    }

    /** Tarih metnini LocalDate'e cevirir, gecersizse IllegalArgumentException firlatir. */
    protected static LocalDate tarihCoz(String tarih) {
        try {
            return LocalDate.parse(tarih, BICIM);
        } catch (Exception e) {
            throw new IllegalArgumentException("tarih gg.aa.yyyy biciminde olmali.");
        }
    }

    /** Islem turune gore butceye etkisini dondurur. */
    public abstract double butceEtkisi();

    /** Islem turunun adini dondurur. */
    public abstract String tip();

    /** Kayitlari once tarihe, esitlikte numaraya gore siralar. */
    @Override
    public int compareTo(Islem diger) {
        int sonuc = tarih.compareTo(diger.tarih);
        if (sonuc != 0) {
            return sonuc;
        }
        return Integer.compare(getId(), diger.getId());
    }

    /** Kaydin ayini YearMonth olarak dondurur. */
    public YearMonth ayDegeri() {
        return YearMonth.from(tarih);
    }

    /** Kaydi rapor satirina cevirir. */
    @Override
    public String raporSatiri() {
        String isaret = butceEtkisi() < 0 ? "-" : "+";
        return getTarih() + " | " + tip() + " | " + aciklama + " | " + isaret + paraYaz(tutar) + " TL";
    }

    /** Kaydi dosyaya yazilacak tek satira cevirir. */
    public String dosyaSatiri() {
        return "I|" + getId() + "|" + tip() + "|" + temizle(aciklama) + "|" + tutar + "|"
                + getTarih() + "|" + kategori.getAd() + ekAlan();
    }

    /** Alt sinifin dosya satirina ekledigi alanlari dondurur. */
    protected String ekAlan() { return ""; }

    /** Dikey cizgiyi bosluga cevirir, dosya alan sayisi bozulmaz. */
    protected static String temizle(String metin) {
        return metin.replace("|", " ");
    }

    /** Kaydi ekran icin okunur metne cevirir. */
    @Override
    public String toString() {
        return "#" + getId() + " | " + raporSatiri() + " | " + kategori;
    }

    /** Tutari iki basamakli ve isaretsiz metne cevirir. */
    public static String paraYaz(double deger) {
        return String.format(Locale.ROOT, "%.2f", Math.abs(deger));
    }
}
```

## model/Kategori.java (47 satır)

```java
package model;

import java.util.Locale;

/** Kategori: islemlerin ait oldugu ad ve tur bilgisi. */
public class Kategori {
    private String ad;
    private String tip;

    /** Kategoriyi adi ve turuyle olusturur. */
    public Kategori(String ad, String tip) {
        setAd(ad);
        setTip(tip);
    }

    /** Kategori adini dondurur. */
    public String getAd() { return ad; }

    /** Kategori turunu dondurur. */
    public String getTip() { return tip; }

    /** Kategori adini bos olmayacak sekilde ayarlar. */
    public final void setAd(String ad) {
        if (ad == null || ad.trim().isEmpty()) {
            throw new IllegalArgumentException("kategori adi bos olamaz.");
        }
        this.ad = ad.trim();
    }

    /** Kategori turunu yalnizca GELIR veya GIDER kabul eder. */
    public final void setTip(String tip) {
        if (tip == null) {
            throw new IllegalArgumentException("kategori tipi GELIR veya GIDER olmali.");
        }
        String buyuk = tip.trim().toUpperCase(Locale.ROOT);
        if (!buyuk.equals("GELIR") && !buyuk.equals("GIDER")) {
            throw new IllegalArgumentException("kategori tipi GELIR veya GIDER olmali.");
        }
        this.tip = buyuk;
    }

    /** Kategoriyi ekran icin okunur metne cevirir. */
    @Override
    public String toString() {
        return ad + " (" + tip + ")";
    }
}
```

## model/Raporlanabilir.java (7 satır)

```java
package model;

/** Raporlanabilir: rapor satiri uretebilen nesneler icin arayuz. */
public interface Raporlanabilir {
    /** Nesnenin rapor satirini dondurur. */
    String raporSatiri();
}
```

## model/SabitGider.java (50 satır)

```java
package model;

import exception.GecersizTutarException;

/** SabitGider: her ay ayni gunde tekrarlayan gider. */
public class SabitGider extends Gider {
    private int gun;

    /** Sabit gideri olusturur, odeme gununu tarihten alir. */
    public SabitGider(String aciklama, double tutar, String tarih, Kategori kategori, String odeme)
            throws GecersizTutarException {
        this(aciklama, tutar, tarih, kategori, odeme, tarihCoz(tarih).getDayOfMonth());
    }

    /** Sabit gideri olusturur, odeme gununun tarihle ayni oldugunu dogrular. */
    public SabitGider(String aciklama, double tutar, String tarih, Kategori kategori, String odeme, int gun)
            throws GecersizTutarException {
        this(aciklama, tutar, tarih, kategori, odeme, gun, 0);
    }

    /** Dosyadan yuklemede kaydin numarasini da kullanir. */
    public SabitGider(String aciklama, double tutar, String tarih, Kategori kategori, String odeme,
            int gun, int id) throws GecersizTutarException {
        super(aciklama, tutar, tarih, kategori, odeme, id);
        if (gun < 1 || gun > 31) {
            throw new IllegalArgumentException("odeme gunu 1-31 arasi olmali.");
        }
        if (gun != tarihCoz(tarih).getDayOfMonth()) {
            throw new IllegalArgumentException("odeme gunu tarihteki gunle ayni olmali.");
        }
        this.gun = gun;
    }

    /** Odeme gununu dondurur. */
    public int getGun() { return gun; }

    /** Islem turunu dondurur. */
    @Override
    public String tip() { return "Sabit Gider"; }

    /** Odeme yontemi ve gunu dosya satirina ekler. */
    @Override
    protected String ekAlan() { return "|" + temizle(getOdeme()) + "|" + gun; }

    /** Sabit gideri ekran icin okunur metne cevirir. */
    @Override
    public String toString() {
        return super.toString() + " | Her ayin " + gun + ". gunu";
    }
}
```

## service/ButceService.java (274 satır)

```java
package service;

import java.io.IOException;
import java.nio.file.Files;
import java.nio.file.Path;
import java.time.YearMonth;
import java.time.format.DateTimeFormatter;
import java.time.format.ResolverStyle;
import java.util.ArrayList;
import java.util.Collections;
import java.util.Comparator;
import java.util.HashMap;
import java.util.Iterator;
import java.util.List;
import java.util.Locale;
import java.util.stream.Collectors;
import exception.GecersizTutarException;
import exception.KayitBulunamadiException;
import model.ButceHesabi;
import model.Gelir;
import model.Gider;
import model.Islem;
import model.Kategori;
import model.Raporlanabilir;
import model.SabitGider;

/** ButceService: hesaplama, listeler, raporlar ve dosya islemleri. */
public class ButceService {
    private static final String DOSYA = "data/islemler.txt";
    private static final DateTimeFormatter AY_BICIM =
            DateTimeFormatter.ofPattern("MM.uuuu").withResolverStyle(ResolverStyle.STRICT);
    private static final YearMonth VARSAYILAN_AY = YearMonth.of(2026, 11);
    private ButceHesabi hesap;
    private ArrayList<Islem> islemler = new ArrayList<>();
    private HashMap<String, Kategori> kategoriler = new HashMap<>();
    private int atlananSatir = 0;

    /** Servisi verilen hesap bilgisiyle olusturur. */
    public ButceService(ButceHesabi hesap) { this.hesap = hesap; }

    /** Kayit listesini degistirilemez gorunum olarak dondurur. */
    public List<Islem> getIslemler() { return Collections.unmodifiableList(islemler); }

    /** Hic kategori yuklu degilse true doner. */
    public boolean kategoriYokMu() { return kategoriler.isEmpty(); }

    /** Okunamayan dosya satiri sayisini dondurur. */
    public int getAtlananSatir() { return atlananSatir; }

    /** Kategori adini arama anahtarina cevirir: bosluklari atar, Turkce I harflerini i yapar. */
    private String anahtar(String ad) {
        return ad.trim().replace('\u0130', 'i').replace('\u0131', 'i').toLowerCase(Locale.ROOT);
    }

    /** Kategoriyi anahtariyla sozluge ekler. */
    public void kategoriEkle(Kategori k) {
        kategoriler.put(anahtar(k.getAd()), k);
    }

    /** Verilen adda kategori varsa dondurur, yoksa null dondurur. */
    public Kategori kategoriBul(String ad) {
        if (ad == null) return null;
        return kategoriler.get(anahtar(ad));
    }

    /** Kaydi turu ile kategorisinin uyumunu kontrol ederek listeye ekler. */
    public void islemEkle(Islem i) {
        String beklenenTip = i instanceof Gelir ? "GELIR" : "GIDER";
        if (!i.getKategori().getTip().equals(beklenenTip)) {
            throw new IllegalArgumentException("kategori turu islem turune uygun degil.");
        }
        i.getId();
        islemler.add(i);
    }

    /** Numarasi verilen kaydi siler, bulamazsa KayitBulunamadiException firlatir. */
    public void islemSil(int id) throws KayitBulunamadiException {
        Iterator<Islem> gezen = islemler.iterator();
        while (gezen.hasNext()) {
            if (gezen.next().getId() == id) {
                gezen.remove();
                return;
            }
        }
        throw new KayitBulunamadiException("kayit bulunamadi: #" + id);
    }

    /** Butun kayitlari ekrana yazar. */
    public void tumIslemleriListele() {
        System.out.println("------- KAYITLI ISLEMLER -------");
        islemler.forEach(System.out::println);
        System.out.println("Toplam kayit: " + islemler.size());
    }

    /** Kategorileri ekrana yazar. */
    public void kategorileriListele() {
        System.out.println("Kategoriler:");
        kategoriler.values().forEach(System.out::println);
    }

    /** Arti etkili kayitlarin toplamini dondurur. */
    public double toplamGelir() {
        return islemler.stream().filter(i -> i.butceEtkisi() > 0)
                .mapToDouble(Islem::butceEtkisi).sum();
    }

    /** Eksi etkili kayitlarin toplamini duz sayi olarak dondurur. */
    public double toplamGider() {
        return islemler.stream().filter(i -> i.butceEtkisi() < 0)
                .mapToDouble(i -> -i.butceEtkisi()).sum();
    }

    /** Baslangic bakiye ile gelir ve gideri birlestirip net bakiyeyi dondurur. */
    public double netBakiye() {
        return hesap.getBaslangicBakiye() + toplamGelir() - toplamGider();
    }

    /** Kayitlardaki en son ayi MM.yyyy biciminde dondurur. */
    public String sonAy() {
        YearMonth enSon = islemler.stream()
                .map(i -> i.ayDegeri())
                .max(Comparator.naturalOrder())
                .orElse(VARSAYILAN_AY);
        return enSon.format(AY_BICIM);
    }

    /** Ay metnini YearMonth'a cevirir, gecersizse IllegalArgumentException firlatir. */
    private YearMonth ayCoz(String ay) {
        try {
            return YearMonth.parse(ay.trim(), AY_BICIM);
        } catch (Exception e) {
            throw new IllegalArgumentException("ay MM.yyyy biciminde olmali.");
        }
    }

    /** Verilen ayin gider toplamini dondurur. */
    public double aylikGider(String ay) {
        YearMonth ayDegeri = ayCoz(ay);
        return islemler.stream()
                .filter(i -> i.ayDegeri().equals(ayDegeri) && i.butceEtkisi() < 0)
                .mapToDouble(i -> -i.butceEtkisi()).sum();
    }

    /** Butce ozetini ekrana yazar. */
    public void butceOzeti() {
        String ay = sonAy();
        double buAyGider = aylikGider(ay);
        String limitDurumu = hesap.limitAsildiMi(buAyGider) ? "Sinir asildi" : "Sinir asilmadi";
        double net = netBakiye();
        String netMetni = (net < 0 ? "-" : "") + Islem.paraYaz(net);
        System.out.println("---- BUTCE OZETI ----");
        System.out.println("Hesap        : " + hesap);
        System.out.println("Baslangic    : " + Islem.paraYaz(hesap.getBaslangicBakiye()) + " TL");
        System.out.println("Toplam gelir : " + Islem.paraYaz(toplamGelir()) + " TL");
        System.out.println("Toplam gider : " + Islem.paraYaz(toplamGider()) + " TL");
        System.out.println("Net bakiye   : " + netMetni + " TL");
        System.out.println("Son ay (" + ay + ") gider: " + Islem.paraYaz(buAyGider)
                + " TL, limit: " + Islem.paraYaz(hesap.getAylikLimit()) + " TL");
        System.out.println("Limit durumu : " + limitDurumu);
    }

    /** Islem turlerinin sayisini ekrana yazar. */
    public void tipAnalizi() {
        long gelir = islemler.stream().filter(i -> i instanceof Gelir).count();
        long sabit = islemler.stream().filter(i -> i instanceof SabitGider).count();
        long gider = islemler.stream().filter(i -> i instanceof Gider && !(i instanceof SabitGider)).count();
        System.out.println("Gelir: " + gelir + " | Gider: " + gider
                + " | Sabit gider: " + sabit + " | Toplam: " + islemler.size());
    }

    /** Kayitlari tarihe veya tutara gore sirali yeni bir listeye kopyalar. */
    public ArrayList<Islem> sirala(boolean tutaraGore) {
        if (tutaraGore) {
            return islemler.stream().sorted(Comparator.comparingDouble(Islem::getTutar).reversed())
                    .collect(Collectors.toCollection(ArrayList::new));
        }
        return islemler.stream().sorted().collect(Collectors.toCollection(ArrayList::new));
    }

    /** Kategori adina gore toplam tutarlari dondurur. */
    public HashMap<String, Double> kategoriOzeti() {
        return islemler.stream().collect(Collectors.groupingBy(
                i -> i.getKategori().getAd(), HashMap::new, Collectors.summingDouble(Islem::getTutar)));
    }

    /** Verilen ayin kayitlarini tarih sirali rapor satirlari olarak dondurur. */
    public ArrayList<String> aylikRapor(String ay) {
        YearMonth ayDegeri = ayCoz(ay);
        return islemler.stream().filter(i -> i.ayDegeri().equals(ayDegeri)).sorted()
                .map(Raporlanabilir::raporSatiri).collect(Collectors.toCollection(ArrayList::new));
    }

    /** Dosyadaki kategorileri ve islemleri okur, dosya yoksa false dondurur. */
    public boolean yukle() {
        atlananSatir = 0;
        if (!Files.exists(Path.of(DOSYA))) return false;
        try {
            ArrayList<String> satirlar = new ArrayList<>(Files.readAllLines(Path.of(DOSYA)));
            if (!satirlar.isEmpty() && satirlar.get(0).startsWith("\uFEFF")) {
                satirlar.set(0, satirlar.get(0).substring(1));
            }
            for (String satir : satirlar) {
                if (satir.isBlank()) continue;
                try {
                    String[] parca = satir.split("\\|", -1);
                    if (parca[0].equals("K")) {
                        kategoriEkle(new Kategori(parca[1], parca[2]));
                    } else if (!parca[0].equals("I")) {
                        atlananSatir++;
                    }
                } catch (Exception bozukSatir) {
                    atlananSatir++;
                }
            }
            for (String satir : satirlar) {
                if (satir.isBlank()) continue;
                try {
                    String[] parca = satir.split("\\|", -1);
                    if (parca[0].equals("I")) islemSatiriOlustur(parca);
                } catch (Exception bozukSatir) {
                    atlananSatir++;
                }
            }
        } catch (IOException e) {
            System.out.println("Uyari: dosya okunamadi.");
        }
        return true;
    }

    /** I satirindan kaydin numarasini, turunu ve alanlarini okuyup nesneyi olusturur. */
    private void islemSatiriOlustur(String[] parca) throws GecersizTutarException {
        int id = Integer.parseInt(parca[1]);
        if (id <= 0 || islemler.stream().anyMatch(mevcut -> mevcut.getId() == id)) {
            throw new IllegalArgumentException("gecersiz kayit numarasi.");
        }
        String tur = parca[2];
        Kategori kategori = kategoriBul(parca[6]);
        if (kategori == null) {
            throw new IllegalArgumentException("kategori bulunamadi.");
        }
        double tutar = Double.parseDouble(parca[4]);
        Islem islem;
        if (tur.equals("Gelir")) {
            islem = new Gelir(parca[3], tutar, parca[5], kategori, parca[7], id);
        } else if (tur.equals("Sabit Gider")) {
            int gun = Integer.parseInt(parca[8]);
            islem = new SabitGider(parca[3], tutar, parca[5], kategori, parca[7], gun, id);
        } else if (tur.equals("Gider")) {
            islem = new Gider(parca[3], tutar, parca[5], kategori, parca[7], id);
        } else {
            throw new IllegalArgumentException("bilinmeyen tur.");
        }
        islemEkle(islem);
    }

    /** Kategorileri ve islemleri dosyaya yazar, basariliysa true dondurur. */
    public boolean kaydet() {
        ArrayList<String> satirlar = new ArrayList<>();
        for (Kategori k : kategoriler.values()) {
            satirlar.add("K|" + k.getAd() + "|" + k.getTip());
        }
        for (Islem i : islemler) {
            satirlar.add(i.dosyaSatiri());
        }
        try {
            Files.createDirectories(Path.of("data"));
            Files.write(Path.of(DOSYA), satirlar);
            return true;
        } catch (IOException e) {
            System.out.println("Uyari: dosyaya yazilamadi.");
            return false;
        }
    }
}
```
