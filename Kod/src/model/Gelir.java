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
