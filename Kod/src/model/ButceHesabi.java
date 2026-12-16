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
