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
