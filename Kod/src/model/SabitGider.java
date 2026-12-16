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
