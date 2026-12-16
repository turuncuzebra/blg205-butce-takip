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
