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
